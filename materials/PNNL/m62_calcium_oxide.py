# 62 - Calcium Oxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=131.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-55.
# Matweb density is 3.34.

from elsa import EMaterial

m62 = EMaterial(name="Calcium Oxide", color=(128, 61, 86))
m62.set_density("g/cm3", 3.300000)
m62.add_nuclide("O16", 4.987850e-01)
m62.add_nuclide("O17", 1.900000e-04)
m62.add_nuclide("O18", 1.025000e-03)
m62.add_nuclide("Ca40", 4.847050e-01)
m62.add_nuclide("Ca42", 3.235000e-03)
m62.add_nuclide("Ca43", 6.750000e-04)
m62.add_nuclide("Ca44", 1.043000e-02)
m62.add_nuclide("Ca46", 2.000000e-05)
m62.add_nuclide("Ca48", 9.350000e-04)
