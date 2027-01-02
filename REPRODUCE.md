# Atlas Quant · Reproducibility exercise

**Two simulated trades finish at the same price. Would they still agree after costs?**

Use the [2 January 2027 source snapshot](https://github.com/Albertito-AI/atlas-quant/tree/5ffb6e4656083c393011177d815bef0781e337f7). Write down your decision and the passage or value on which it depends before opening the guide.

<details>
<summary>Review the reasoning</summary>

Use an invented price series and the same order timing. Compare balances before and after a stated fee and keep absent prices missing.

**Boundary of the conclusion**
Use stored or synthetic inputs only. No collection or trading is needed.

</details>

## Find the evidence

- [README.md](https://github.com/Albertito-AI/atlas-quant/blob/5ffb6e4656083c393011177d815bef0781e337f7/README.md)
- [docs/USER_GUIDE.md](https://github.com/Albertito-AI/atlas-quant/blob/5ffb6e4656083c393011177d815bef0781e337f7/docs/USER_GUIDE.md)
- [docs/MATHEMATICS.md](https://github.com/Albertito-AI/atlas-quant/blob/5ffb6e4656083c393011177d815bef0781e337f7/docs/MATHEMATICS.md)
- [docs/VALIDATION.md](https://github.com/Albertito-AI/atlas-quant/blob/5ffb6e4656083c393011177d815bef0781e337f7/docs/VALIDATION.md)
- [docs/opsbook/pilot-plan.json](https://github.com/Albertito-AI/atlas-quant/blob/5ffb6e4656083c393011177d815bef0781e337f7/docs/opsbook/pilot-plan.json)

## Compare the workflow

Compute one-step fractional changes for identical finite, positive synthetic prices without filling gaps.

Use [pandas Series.pct_change](https://pandas.pydata.org/docs/reference/api/pandas.Series.pct_change.html) as the reference point. Keep inputs and scoring criteria fixed. Record errors before comparing elapsed times.

- **Measure** Maximum absolute difference across all paired values, and paired median elapsed time.
- **Scope** Only the numeric kernel is timed. The separate drawdown fixture checks recovery after underflow.

This is a comparison design. It makes no claim of superiority.

## Check a local copy

The following command checks the selected bytes at the linked revision from the repository root using GNU coreutils. It reads local files only. If a file differs, check the revision and line endings before relying on it. A later revision may legitimately differ.

```sh
sha256sum --check <<'DIGESTS'
bee543ce966e6cd1fc268facecd3f8dc18c5a8e922289cc0cb6a41d0a6ed3407  README.md
8f5e83d427026b7274dc2741f2d32cbb8a42900d35df7e9b9644437ceb23ab72  docs/USER_GUIDE.md
0c5abea9732c7b486d3d6274847e84ebfa52af00b7b1642c2c0965f189334f39  docs/MATHEMATICS.md
2e10902ff2884f4fddf5a9f9bfc070596c706ea3657a20989ecfeef55bce89fd  docs/VALIDATION.md
539a3f76be8619152aca43edf1f5d7cc9d9f49db5dcd3029dc33f4813c233f6f  docs/opsbook/pilot-plan.json
DIGESTS
```

These digests check the selected files. They cannot establish the correctness of a decision. Keep your source revision, evidence, decision and any unresolved issue together.
