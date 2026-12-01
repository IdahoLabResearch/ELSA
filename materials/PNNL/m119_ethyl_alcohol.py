# 119 - Ethyl Alcohol
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=153.
# Formula from p.3-232 of CRC Handbook of Chemistry and Physics, 89th ed (http://www.hbcpnetbase.com/).
# Table 51.120 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960).

from elsa import EMaterial

m119 = EMaterial(name="Ethyl Alcohol", color=(104, 54, 111))
m119.set_density("g/cm3", 0.789300)
m119.add_nuclide("H1", 6.665900e-01)
m119.add_nuclide("H2", 7.666667e-05)
m119.add_nuclide("C12", 2.198444e-01)
m119.add_nuclide("C13", 2.377778e-03)
m119.add_nuclide("O16", 1.108411e-01)
m119.add_nuclide("O17", 4.222222e-05)
m119.add_nuclide("O18", 2.277778e-04)
