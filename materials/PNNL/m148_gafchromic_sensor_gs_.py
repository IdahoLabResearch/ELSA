# 148 - Gafchromic Sensor (GS)
# physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html

from elsa import EMaterial

m148 = EMaterial(name="Gafchromic Sensor (GS)", color=(189, 73, 113))
m148.set_density("g/cm3", 1.300000)
m148.add_nuclide("H1", 5.580134e-01)
m148.add_nuclide("H2", 6.417893e-05)
m148.add_nuclide("C12", 3.129281e-01)
m148.add_nuclide("C13", 3.384545e-03)
m148.add_nuclide("N14", 5.005188e-02)
m148.add_nuclide("N15", 1.828545e-04)
m148.add_nuclide("O16", 7.519187e-02)
m148.add_nuclide("O17", 2.864251e-05)
m148.add_nuclide("O18", 1.545188e-04)
