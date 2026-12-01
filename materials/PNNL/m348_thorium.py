# 348 - Thorium
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=090.

from elsa import EMaterial

m348 = EMaterial(name="Thorium", color=(251, 98, 0))
m348.set_density("g/cm3", 11.720000)
m348.add_nuclide("Th232", 1.000000e00)
