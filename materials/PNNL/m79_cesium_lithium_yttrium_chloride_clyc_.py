# 79 - Cesium Lithium Yttrium Chloride (CLYC)
# Density and formula from https://www.americanelements.com/clyc-ce-scintillation-crystal

from elsa import EMaterial

m79 = EMaterial(name="Cesium Lithium Yttrium Chloride (CLYC)", color=(174, 191, 116))
m79.set_density("g/cm3", 3.310000)
m79.add_nuclide("Cs133", 2.000000e-01)
m79.add_nuclide("Li6", 7.590000e-03)
m79.add_nuclide("Li7", 9.241000e-02)
m79.add_nuclide("Y89", 1.000000e-01)
m79.add_nuclide("Cl35", 4.545600e-01)
m79.add_nuclide("Cl37", 1.454400e-01)
