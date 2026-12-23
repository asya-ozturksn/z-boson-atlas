# Measuring the Z boson mass with ATLAS open data

A short analysis of real proton–proton collision data recorded by the ATLAS experiment at CERN in 2016. Starting from 664,613 events, I select same-flavour, opposite-charge lepton pairs and reconstruct their invariant mass. Three resonances appear in the spectrum — the J/ψ, the Υ and the Z boson — and the Z peak falls between 90 and 91 GeV, in agreement with its accepted mass of 91.19 GeV.

The full write-up is in [`RESEARCH_SUMMARY.md`](RESEARCH_SUMMARY.md).

## Figures

**Dilepton invariant mass spectrum (2–200 GeV, logarithmic axes)**

![Invariant mass spectrum](spektrum.png)

**Electron and muon channels compared in the Z region**

![Electron vs muon channels](kanallar.png)

## Repository contents

| File | Description |
|---|---|
| `z_bozonu.ipynb` | Main analysis notebook |
| `z_tepesi.py` | Standalone script producing the Z peak histogram |
| `RESEARCH_SUMMARY.md` | One-page research summary |
| `requirements.txt` | Python package versions used |

## Data

The data file is not included in this repository because of its size (123 MB). It can be downloaded from the CERN Open Data Portal:

- Record: https://opendata.cern.ch/record/15007
- File: `data_A.exactly2lep.root`

Place the downloaded file in a `veri/` folder at the root of the project.

## Running the analysis

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Then open `z_bozonu.ipynb` and run the cells in order.

## Credit

Data: ATLAS Collaboration (2020), *ATLAS 13 TeV samples collection — exactly two leptons*, CERN Open Data Portal, DOI 10.7483/OPENDATA.ATLAS.OHZ7.RFNH. Released under CC0 1.0. Neither ATLAS nor CERN endorses this work.
