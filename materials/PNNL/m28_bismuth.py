# 28 - Bismuth
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=083.

from elsa import EMaterial

m28 = EMaterial(name="Bismuth", color=(64, 252, 3))
m28.set_density("g/cm3", 9.747000)
m28.add_nuclide("Bi209", 1.000000e00)
