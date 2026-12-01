# 393 - Water, Vapor
# Density = 7.56182E-04 g/cm3 from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=277.

from elsa import EMaterial

m393 = EMaterial(name="Water, Vapor", color=(34, 34, 249))
m393.set_density("g/cm3", 0.000756)
m393.add_nuclide("H1", 6.665900e-01)
m393.add_nuclide("H2", 7.666667e-05)
m393.add_nuclide("O16", 3.325233e-01)
m393.add_nuclide("O17", 1.266667e-04)
m393.add_nuclide("O18", 6.833333e-04)
