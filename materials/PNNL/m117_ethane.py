# 117 - Ethane
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=152.

from elsa import EMaterial

m117 = EMaterial(name="Ethane", color=(57, 15, 63))
m117.set_density("g/cm3", 0.001253)
m117.add_nuclide("H1", 7.499138e-01)
m117.add_nuclide("H2", 8.625000e-05)
m117.add_nuclide("C12", 2.473250e-01)
m117.add_nuclide("C13", 2.675000e-03)
