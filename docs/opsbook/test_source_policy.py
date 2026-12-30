"""Adversarial policy-gate tests; these never acquire external data."""
import copy
from contextlib import redirect_stderr, redirect_stdout
from datetime import date, datetime, timezone
import io
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import verify_source_policy as gate
from verify_source_policy import check_plan


class SourcePolicyTests(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(Path(__file__).with_name('archive-plan.json').read_text())
        self.today = date(2026, 11, 13)

    def test_reviewed_noncommercial_plan(self):
        self.assertTrue(check_plan(self.plan, today=self.today)['pass'])

    def test_each_unresolved_live_source_is_refused(self):
        for source in ('binance_live', 'kraken_live', 'coinbase_live'):
            with self.subTest(source=source):
                self.plan['sources'] = [source]
                with self.assertRaises(ValueError):
                    check_plan(self.plan, today=self.today)

    def test_commercial_vision_use_is_refused(self):
        self.plan['use'] = 'commercial_use'
        with self.assertRaises(ValueError):
            check_plan(self.plan, today=self.today)

    def test_known_open_source_can_be_separately_scoped(self):
        self.plan['sources'] = ['nea_pm25']
        self.plan['use'] = 'commercial_use'
        self.assertTrue(check_plan(self.plan, today=self.today)['pass'])

    def test_unknown_source_or_purpose_is_refused(self):
        for key, value in [('sources', ['not_reviewed']), ('use', 'unbounded-ai-training')]:
            with self.subTest(field=key):
                proposal = copy.deepcopy(self.plan)
                proposal[key] = value
                with self.assertRaises(ValueError):
                    check_plan(proposal, today=self.today)

    def test_review_expiry_and_future_review_fail(self):
        for today in (date(2026, 12, 13), date(2026, 11, 12)):
            with self.subTest(today=today):
                with self.assertRaises(ValueError):
                    check_plan(self.plan, today=today)

    def test_no_silent_extension_of_review_window(self):
        self.plan['review_due'] = '2027-12-13'
        with self.assertRaises(ValueError):
            check_plan(self.plan, today=self.today)

    def test_conditions_acknowledgement_and_nonempty_plan(self):
        for key, value in [('acknowledge_conditions', False), ('sources', []), ('sources', ['nea_pm25', 'nea_pm25'])]:
            with self.subTest(field=key, value=value):
                proposal = copy.deepcopy(self.plan)
                proposal[key] = value
                with self.assertRaises(ValueError):
                    check_plan(proposal, today=self.today)


class RefusalEvidenceTests(unittest.TestCase):
    """Exercise the actual CLI entry point without reading or writing runner output."""

    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.plans = self.root / 'docs/opsbook'
        self.plans.mkdir(parents=True)
        for name in ('nea-plan.json', 'archive-plan.json'):
            (self.plans / name).write_bytes(Path(__file__).with_name(name).read_bytes())
        checks = json.loads(Path(__file__).with_name('checks.json').read_text())
        self.command = checks['review-source-permissions']
        self.assertEqual(self.command, ['python', 'docs/opsbook/verify_source_policy.py'])

    def run_gate(self, job, *, day=date(2026, 12, 13), workflow='Atlas public-data observatory'):
        env = {'GITHUB_ACTIONS': 'true', 'GITHUB_WORKFLOW': workflow, 'GITHUB_JOB': job}
        with (
            patch.dict(gate.os.environ, env, clear=True),
            patch.object(gate, 'ROOT', self.root),
            patch.object(gate.sys, 'argv', self.command[1:]),
            patch.object(gate, 'datetime') as clock,
            redirect_stdout(io.StringIO()) as output,
        ):
            clock.now.return_value = datetime.combine(day, datetime.min.time(), timezone.utc)
            status = gate.main()
            self.assertEqual(json.loads(output.getvalue())['pass'], status == 0)
            return status

    def test_job_requires_its_single_source_and_exact_research_purpose(self):
        day = date(2026, 11, 14)
        for job, name, other in [('environment', 'nea-plan.json', 'binance_vision'),
                                 ('historical-research', 'archive-plan.json', 'nea_pm25')]:
            path = self.plans / name
            plan = json.loads(path.read_text())
            self.assertEqual(self.run_gate(job, day=day), 0)
            for change in ({'sources': [other]}, {'sources': ['nea_pm25', 'binance_vision']},
                           {'use': 'noncommercial_publication'}, {'use': 'commercial_use'},
                           {'review_due': day.isoformat()}):
                with self.subTest(job=job, change=change):
                    path.write_text(json.dumps({**plan, **change}))
                    self.assertEqual(self.run_gate(job, day=day, workflow='offline'), 1)
            path.write_text(json.dumps(plan))
        for job in ('', 'unrelated'):
            self.assertEqual(self.run_gate(job, day=day), 1)

    def test_missing_archive_cannot_authorise_history_or_block_nea(self):
        (self.plans / 'archive-plan.json').unlink()
        day = date(2026, 11, 14)
        self.assertEqual(self.run_gate('environment', day=day), 0)
        self.assertEqual(self.run_gate('historical-research', day=day), 1)
        self.assertTrue((self.root / 'output/source-policy-refusal.json').is_file())

    def test_workflow_gates_each_matching_collection_first(self):
        workflow = Path(__file__).resolve().parents[2] / '.github/workflows/observatory.yml'
        jobs = workflow.read_text(encoding='utf-8').split('\njobs:\n', 1)[1]
        environment, history = jobs.split('\n  historical-research:\n')
        self.assertTrue(environment.startswith('  environment:\n'))
        for block, source in [(environment, 'nea'), (history, 'binance')]:
            self.assertEqual(block.count('python -m observatory collect '), 1)
            check = block.index('python .opsbook/bin/opsbook.py verify ')
            binding = block.index('--checks docs/opsbook/checks.json', check)
            self.assertLess(binding, block.index(f'python -m observatory collect --sources {source} '))
            self.assertNotIn('continue-on-error', block)

    def test_expired_review_fails_and_only_writes_environment_refusal(self):
        self.assertEqual(self.run_gate('environment'), 1)
        path = self.root / 'output/environment/source-policy-refusal.json'
        self.assertEqual([p for p in (self.root / 'output').rglob('*') if p.is_file()], [path])
        receipt = json.loads(path.read_text())
        self.assertIs(receipt['pass'], False)
        self.assertEqual(receipt['job'], 'environment')
        self.assertEqual(receipt['reason'], 'source_review_due')

    def test_invalid_market_plan_never_copies_input_to_artefact(self):
        (self.plans / 'archive-plan.json').write_text('{"schema":1,"private":"example-marker"}')
        self.assertEqual(self.run_gate('historical-research'), 1)
        text = (self.root / 'output/source-policy-refusal.json').read_text()
        self.assertNotIn('example-marker', text)
        self.assertEqual(json.loads(text)['reason'], 'source_plan_rejected')
        self.assertFalse((self.root / 'output/market').exists())

    def test_passing_review_and_unrelated_workflow_leave_output_free(self):
        self.assertEqual(self.run_gate('environment', day=date(2026, 11, 13)), 0)
        self.assertEqual(self.run_gate('environment', workflow='Tests and package'), 1)
        self.assertEqual(self.run_gate('unrelated'), 1)
        self.assertFalse((self.root / 'output').exists())

    def test_existing_output_cannot_be_overwritten_or_turn_failure_into_success(self):
        path = self.root / 'output/source-policy-refusal.json'
        path.parent.mkdir()
        path.write_text('existing')
        with redirect_stderr(io.StringIO()) as errors:
            self.assertEqual(self.run_gate('historical-research'), 1)
        self.assertIn('gate remains closed', errors.getvalue())
        self.assertEqual(path.read_text(), 'existing')


if __name__ == '__main__':
    unittest.main()
