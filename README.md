# Human–AI Team Performance: An AI-Assisted Empirical Reanalysis

Independent educational secondary analysis of Winter (2025), not a publication. See [report](report/Project7_Manuscript.pdf) and [editable manuscript](report/Project7_Manuscript.md).

## Findings
The retained sample (N=1,984) shows a combined score difference of −0.579 points but an own-score difference of −0.029. Assigned counterpart scores account for most of the gap. Four consent-revoked records were excluded in finalization. No claim of novel discovery or direct commitment measurement is made.

## Reproduce
Download the original version 1 archive from [Mendeley Data](https://doi.org/10.17632/y7yhxyf89c.1). Keep it outside the repository. In a terminal opened in this folder, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python analysis/run.py /path/to/downloaded/archive.zip
```

Replace the last path with the actual file path (quote it if it contains spaces). The script checks the exact SHA-256, reconstructs scores and writes aggregate CSVs and figures. See `results/verification.txt` for actual testing. Python 3.13.5 was used. No raw data are included.

Keep this repository private. See [source and checksum](data/README.md). Use standard Python without optimization so assertions remain active. The historical run is documented in results/verification.txt. Run python analysis/check_results.py to verify the saved aggregate calculations.
