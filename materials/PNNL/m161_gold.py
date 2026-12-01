# 161 - Gold
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=079.

from elsa import EMaterial

m161 = EMaterial(name="Gold", color=(255, 232, 0))
m161.set_density("g/cm3", 19.320000)
m161.add_nuclide("Au197", 1.000000e00)
