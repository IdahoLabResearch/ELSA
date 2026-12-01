# 357 - Tissue, Ovary
# http://physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html
# Based on the International Commission on Radiation Units and Measurements (ICRU-44).

from elsa import EMaterial

m357 = EMaterial(name="Tissue, Ovary", color=(239, 151, 151))
m357.set_density("g/cm3", 1.050000)
m357.add_nuclide("H1", 6.431480e-01)
m357.add_nuclide("H2", 7.397052e-05)
m357.add_nuclide("C12", 4.730070e-02)
m357.add_nuclide("C13", 5.115915e-04)
m357.add_nuclide("N14", 1.054164e-02)
m357.add_nuclide("N15", 3.851175e-05)
m357.add_nuclide("O16", 2.956802e-01)
m357.add_nuclide("O17", 1.126322e-04)
m357.add_nuclide("O18", 6.076209e-04)
m357.add_nuclide("Na23", 5.371761e-04)
m357.add_nuclide("P31", 3.987102e-04)
m357.add_nuclide("S32", 3.658172e-04)
m357.add_nuclide("S33", 2.888334e-06)
m357.add_nuclide("S34", 1.636723e-05)
m357.add_nuclide("S36", 3.851112e-08)
m357.add_nuclide("Cl35", 2.639105e-04)
m357.add_nuclide("Cl37", 8.444021e-05)
m357.add_nuclide("K39", 2.945642e-04)
m357.add_nuclide("K40", 3.695552e-08)
m357.add_nuclide("K41", 2.125795e-05)
