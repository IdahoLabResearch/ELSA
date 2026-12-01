# 410 - ZnS(Ag):LiF 95wt% 6Li PHOSPHOR POWDER Neutron Detectors
# Density and formula from https://www.crystals.saint-gobain.com/products/zns-and-lif-based-neutron-detectors, which uses a mixture ZnS(Ag)+Li with 0.95% Li.
# Also see PNNL-24895 Improving Neutron Measurements Venture: PNNL FY15 Year-End Report, S.C. Stave et al, PNNL 2015. States 7.27 grains of ZnS to 1 grain of LiF.

from elsa import EMaterial

m410 = EMaterial(
    name="ZnS(Ag):LiF 95wt% 6Li PHOSPHOR POWDER Neutron Detectors", color=(15, 124, 7)
)
m410.set_density("g/cm3", 4.090000)
m410.add_nuclide("Zn64", 2.161221e-01)
m410.add_nuclide("Zn66", 1.218846e-01)
m410.add_nuclide("Zn67", 1.775744e-02)
m410.add_nuclide("Zn68", 8.109522e-02)
m410.add_nuclide("Zn70", 2.681197e-03)
m410.add_nuclide("S32", 4.175195e-01)
m410.add_nuclide("S33", 3.296554e-03)
m410.add_nuclide("S34", 1.868047e-02)
m410.add_nuclide("S36", 4.395405e-05)
m410.add_nuclide("F19", 6.045949e-02)
m410.add_nuclide("Li6", 5.784915e-02)
m410.add_nuclide("Li7", 2.610346e-03)
