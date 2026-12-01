# 112 - Copper
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=029.

from elsa import EMaterial

m112 = EMaterial(name="Copper", color=(126, 46, 4))
m112.set_density("g/cm3", 8.960000)
m112.add_nuclide("Cu63", 6.915000e-01)
m112.add_nuclide("Cu65", 3.085000e-01)
