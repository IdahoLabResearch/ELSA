# 7 - Aluminum Oxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=106.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-45.

from elsa import EMaterial

m7 = EMaterial(name="Aluminum Oxide", color=(164, 164, 164))
m7.set_density("g/cm3", 3.970000)
m7.add_nuclide("O16", 5.985420e-01)
m7.add_nuclide("O17", 2.280000e-04)
m7.add_nuclide("O18", 1.230000e-03)
m7.add_nuclide("Al27", 4.000000e-01)
