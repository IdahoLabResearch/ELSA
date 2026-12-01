# 6 - Aluminum
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=013.

from elsa import EMaterial

m6 = EMaterial(name="Aluminum", color=(155, 155, 155))
m6.set_density("g/cm3", 2.698900)
m6.add_nuclide("Al27", 1.000000e00)
