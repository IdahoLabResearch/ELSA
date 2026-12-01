# 80 - Cesium Lithium Yttrium Chloride (CLYC) with 95% Li6 Enrichment
# Density and formula from https://www.americanelements.com/clyc-ce-scintillation-crystal, enrichment of 6Li or 7Li can vary wiht application, the following reference cites 95% enriched 6Li and also 99% 7Li.
# https://www.researchgate.net/publication/302196499_Fast_neutron_measurements_with_7Li_and_6Li_enriched_CLYC_scintillators

from elsa import EMaterial

m80 = EMaterial(
    name="Cesium Lithium Yttrium Chloride (CLYC) with 95% Li6 Enrichment",
    color=(91, 55, 159),
)
m80.set_density("g/cm3", 3.310000)
m80.add_nuclide("Cs133", 2.000000e-01)
m80.add_nuclide("Li6", 9.568249e-02)
m80.add_nuclide("Li7", 4.317512e-03)
m80.add_nuclide("Y89", 1.000000e-01)
m80.add_nuclide("Cl35", 4.545600e-01)
m80.add_nuclide("Cl37", 1.454400e-01)
