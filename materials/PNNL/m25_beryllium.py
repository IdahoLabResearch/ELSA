# 25 - Beryllium
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=004.

from elsa import EMaterial

m25 = EMaterial(name="Beryllium", color=(166, 0, 255))
m25.set_density("g/cm3", 1.848000)
m25.add_nuclide("Be9", 1.000000e00)
