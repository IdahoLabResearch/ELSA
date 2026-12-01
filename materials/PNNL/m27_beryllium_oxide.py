# 27 - Beryllium Oxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=116.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-51.
# Density = 2.3 g/cm3 for hot-pressed blocks (Table 51.14, Reactor Handbook, 2nd edition, Vol. 1, Materials, C. R. Tipton, 1960).

from elsa import EMaterial

m27 = EMaterial(name="Beryllium Oxide", color=(160, 0, 249))
m27.set_density("g/cm3", 3.010000)
m27.add_nuclide("Be9", 5.000000e-01)
m27.add_nuclide("O16", 4.987850e-01)
m27.add_nuclide("O17", 1.900000e-04)
m27.add_nuclide("O18", 1.025000e-03)
