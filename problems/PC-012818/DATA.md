# Reproduction data

`analysis.py` requires the authors' two `.vul` output files from Zenodo record [12696879](https://doi.org/10.5281/zenodo.12696879). Download the files into a local `sources/` directory next to this document:

```bash
mkdir -p sources
curl -L 'https://zenodo.org/api/records/12696879/files/Nominal_Bkzz_SO2.vul/content' -o sources/Nominal_Bkzz_SO2.vul
curl -L 'https://zenodo.org/api/records/12696879/files/A_Dkzz_SO2.vul/content' -o sources/A_Dkzz_SO2.vul
python3 analysis.py
```

The script checks the record's MD5 digests before unpickling:

| File | Expected MD5 |
| --- | --- |
| `Nominal_Bkzz_SO2.vul` | `daa2072e9226e3aecf22fd44a5799c85` |
| `A_Dkzz_SO2.vul` | `bf5e6d916b79c701fb0978f8b9665810` |

The Zenodo record specifies CC BY 4.0. Downloaded binary files are not checked into this repository.
