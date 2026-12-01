# 317 - Sodium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=011.

from elsa import EMaterial

m317 = EMaterial(name="Sodium", color=(252, 189, 11))
m317.set_density("g/cm3", 0.971000)
m317.add_nuclide("Na23", 1.000000e00)
