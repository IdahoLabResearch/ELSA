# 41 - Boron
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=005.

from elsa import EMaterial

m41 = EMaterial(name="Boron", color=(241, 6, 241))
m41.set_density("g/cm3", 2.370000)
m41.add_nuclide("B10", 1.990000e-01)
m41.add_nuclide("B11", 8.010000e-01)
