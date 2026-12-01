# 231 - Nylon, Type 11 (Rilsan)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=211.
# en.wikipedia.org/wiki/Nylon_11 lists a density range of 1.03-1.05 g/cm3.

from elsa import EMaterial

m231 = EMaterial(name="Nylon, Type 11 (Rilsan)", color=(84, 65, 21))
m231.set_density("g/cm3", 1.425000)
m231.add_nuclide("H1", 6.175760e-01)
m231.add_nuclide("H2", 7.102941e-05)
m231.add_nuclide("C12", 3.200676e-01)
m231.add_nuclide("C13", 3.461765e-03)
m231.add_nuclide("N14", 2.930471e-02)
m231.add_nuclide("N15", 1.070588e-04)
m231.add_nuclide("O16", 2.934029e-02)
m231.add_nuclide("O17", 1.117647e-05)
m231.add_nuclide("O18", 6.029412e-05)
