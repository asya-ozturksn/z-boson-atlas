# Measuring the Z Boson Mass with ATLAS Open Data

**Asya Öztürk — December 2026**

---

## 1. Research Question

Can a clear physical signal be extracted from real proton–proton collision data, and can the mass of a known particle be recovered from it independently? Specifically, this study asks two questions: which particles are visible in the dilepton invariant mass spectrum of the 2016 ATLAS open data, and does the position of the Z boson peak agree with its accepted mass?

## 2. Data Source

The data were released by the ATLAS Collaboration through the CERN Open Data Portal (record 15007, DOI 10.7483/OPENDATA.ATLAS.OHZ7.RFNH) as part of the 2020 educational release. They were recorded in 2016 from proton–proton collisions at a centre-of-mass energy of 13 TeV.

I analysed a single file, `data_A.exactly2lep.root`, containing 664,613 events that had already been skimmed by ATLAS to those with exactly two reconstructed leptons (electrons or muons). The file stores 81 branches; I read six of them: `lep_pt`, `lep_eta`, `lep_phi`, `lep_E`, `lep_charge` and `lep_type`.

## 3. Methodology

The analysis was written in Python. I used `uproot` to read the ROOT file without installing the full ROOT framework, and `awkward` to handle the jagged arrays that arise because the number of leptons per event is not fixed. Plots were produced with `matplotlib`.

**Selection cuts.** Three cuts were applied, each motivated by a property of the Z boson:

1. Exactly two leptons in the event. This cut removed no events, since the file was already skimmed on this condition; I kept it so the selection is explicit and reproducible.
2. Both leptons of the same flavour (two electrons or two muons), because the Z boson does not decay into a mixed electron–muon pair.
3. Opposite electric charge, because the Z boson is neutral and the charges of its decay products must sum to zero. This was tested by requiring the product of the two charges to be negative.

Cuts 2 and 3 together reduced the sample from 664,613 to 613,341 lepton pairs.

**Invariant mass.** For each pair I converted the measured transverse momentum, pseudorapidity and azimuthal angle into Cartesian momentum components, summed the two lepton energies, and computed

```
m² = E² − pₓ² − p_y² − p_z²
```

The invariant mass is independent of the reference frame, so a peak in its distribution corresponds directly to the mass of a parent particle. Energies in the file are stored in MeV and were divided by 1000 to give GeV.

## 4. Preliminary Results

The invariant mass spectrum, plotted on logarithmic axes over the range 2–200 GeV, shows three distinct resonance peaks: the J/ψ near 3.1 GeV, the Υ near 9.5 GeV, and the Z boson near 91 GeV, which is roughly two orders of magnitude larger than the other two. The rising continuum between the peaks is consistent with the Drell–Yan process.

The most populated 1 GeV bin of the Z peak lies between 90 and 91 GeV, in agreement with the accepted Z boson mass of 91.19 GeV.

Splitting the sample by lepton flavour gives 309,727 electron pairs and 303,614 muon pairs. Between 60 and 120 GeV the two distributions have very similar shapes and comparable event counts, and both peak in the same bin. The electron distribution is slightly broader and has a longer low-mass tail, which is expected: electrons lose energy through bremsstrahlung in the detector material more strongly than muons do, and the lost energy is not included in the reconstructed mass. Because electrons and muons are measured by different detector subsystems, their agreement indicates that the peak is a physical signal rather than an artefact of one measurement technique.

## 5. Limitations

This is a preliminary study rather than a full measurement.

- **Single file.** I analysed one data file rather than the complete dataset, so the event counts reported here correspond to a subset of the full 2016 run.
- **Simplified format.** The open data are prepared for education and have been simplified relative to the formats used in ATLAS physics publications.
- **Lepton momentum threshold.** The lowest lepton transverse momentum in the sample is 7 GeV, so resonances below a few GeV cannot be reached with this data.
- **No fit.** I did not fit a curve, such as a Breit–Wigner or Voigt profile, to the Z peak to extract a numerical mass and width; the peak position is quoted from the most populated histogram bin.
- **No background subtraction or systematics.** Background processes were not modelled or subtracted, and no systematic uncertainties were estimated.

## 6. Future Work

- Fit the Z peak to obtain numerical values for its mass and width, and compare the fitted width with the accepted value of about 2.5 GeV.
- Perform the fit separately in the electron and muon channels and compare the two results.
- Add further data files to reduce the statistical uncertainty.
- Compare the data with Monte Carlo simulations in order to separate signal from background.

---

**Code and figures:** https://github.com/asya-ozturksn/z-boson-atlas
