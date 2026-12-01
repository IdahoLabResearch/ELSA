# 190 - Lead Iodide
# Density and formula from https://www.americanelements.com/clyc-ce-scintillation-crystal

from elsa import EMaterial

m190 = EMaterial(name="Lead Iodide", color=(0, 204, 0))
m190.set_density("g/cm3", 6.160000)
m190.add_nuclide("Pb204", 4.666667e-03)
m190.add_nuclide("Pb206", 8.033333e-02)
m190.add_nuclide("Pb207", 7.366667e-02)
m190.add_nuclide("Pb208", 1.746667e-01)
m190.add_nuclide("I127", 6.666667e-01)
