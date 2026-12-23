import uproot
import awkward as ak
import numpy as np
import matplotlib.pyplot as plt

# DIKKAT: buradaki ad, veri/ klasorundeki dosyanin adiyla birebir ayni olmali.
# Kontrol etmek icin terminalde: ls veri/
dosya = "veri/data_A.exactly2lep.root"

with uproot.open(dosya) as f:
    print("Dosyadaki ağaçlar:", f.keys())
    agac = f["mini"]
    olaylar = agac.arrays(
        ["lep_pt", "lep_eta", "lep_phi", "lep_E", "lep_charge", "lep_type"],
        library="ak",
    )

iki_lepton = ak.num(olaylar["lep_pt"]) == 2
o = olaylar[iki_lepton]
ayni_tur = o["lep_type"][:, 0] == o["lep_type"][:, 1]
zit_yuk = o["lep_charge"][:, 0] * o["lep_charge"][:, 1] < 0
o = o[ayni_tur & zit_yuk]


def bilesenler(pt, eta, phi):
    return pt * np.cos(phi), pt * np.sin(phi), pt * np.sinh(eta)


px1, py1, pz1 = bilesenler(o["lep_pt"][:, 0], o["lep_eta"][:, 0], o["lep_phi"][:, 0])
px2, py2, pz2 = bilesenler(o["lep_pt"][:, 1], o["lep_eta"][:, 1], o["lep_phi"][:, 1])

E = o["lep_E"][:, 0] + o["lep_E"][:, 1]
m2 = E**2 - (px1 + px2) ** 2 - (py1 + py2) ** 2 - (pz1 + pz2) ** 2
m2 = m2[m2 > 0]
kutle = ak.to_numpy(np.sqrt(m2)) / 1000
print(f"{len(kutle)} lepton çifti bulundu")

plt.hist(kutle, bins=np.arange(60, 120, 1), histtype="step", color="navy")
plt.xlabel("Lepton çifti kütlesi (GeV)")
plt.ylabel("Olay sayısı")
plt.title("ATLAS 2016 verisi: Z bozonu tepesi")
plt.savefig("z_tepesi.png", dpi=150)
plt.show()
