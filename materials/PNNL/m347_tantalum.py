# 347 - Tantalum
# Density from https://physics.nist.gov/cgi-bin/Star/compos.pl?mode=text&matno=073.

from elsa import EMaterial

m347 = EMaterial(name="Tantalum", color=(152, 8, 93))
m347.set_density("g/cm3", 16.654000)
m347.add_nuclide("Ta180", 1.201000e-04)
m347.add_nuclide("Ta181", 9.998799e-01)
