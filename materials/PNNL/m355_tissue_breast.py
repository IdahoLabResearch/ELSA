# 355 - Tissue, Breast
# http://physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html
# Based on the International Commission on Radiation Units and Measurements (ICRU-44).

from elsa import EMaterial

m355 = EMaterial(name="Tissue, Breast", color=(241, 155, 155))
m355.set_density("g/cm3", 1.020000)
m355.add_nuclide("H1", 6.257003e-01)
m355.add_nuclide("H2", 7.196381e-05)
m355.add_nuclide("C12", 1.627277e-01)
m355.add_nuclide("C13", 1.760019e-03)
m355.add_nuclide("N14", 1.269864e-02)
m355.add_nuclide("N15", 4.639191e-05)
m355.add_nuclide("O16", 1.955287e-01)
m355.add_nuclide("O17", 7.448190e-05)
m355.add_nuclide("O18", 4.018102e-04)
m355.add_nuclide("Na23", 2.588366e-04)
m355.add_nuclide("P31", 1.921172e-04)
m355.add_nuclide("S32", 3.525356e-04)
m355.add_nuclide("S33", 2.783469e-06)
m355.add_nuclide("S34", 1.577299e-05)
m355.add_nuclide("S36", 3.711292e-08)
m355.add_nuclide("Cl35", 1.271644e-04)
m355.add_nuclide("Cl37", 4.068724e-05)
