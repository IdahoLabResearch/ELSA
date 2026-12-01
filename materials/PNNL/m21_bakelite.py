# 21 - Bakelite
# http://physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html

from elsa import EMaterial

m21 = EMaterial(name="Bakelite", color=(198, 38, 83))
m21.set_density("g/cm3", 1.250000)
m21.add_nuclide("H1", 4.317544e-01)
m21.add_nuclide("H2", 4.965747e-05)
m21.add_nuclide("C12", 4.834220e-01)
m21.add_nuclide("C13", 5.228561e-03)
m21.add_nuclide("O16", 7.935203e-02)
m21.add_nuclide("O17", 3.022722e-05)
m21.add_nuclide("O18", 1.630679e-04)
