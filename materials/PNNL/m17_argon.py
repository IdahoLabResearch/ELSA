# 17 - Argon
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=018.

from elsa import EMaterial

m17 = EMaterial(name="Argon", color=(210, 25, 76))
m17.set_density("g/cm3", 0.001662)
m17.add_nuclide("Ar36", 3.336000e-03)
m17.add_nuclide("Ar38", 6.290000e-04)
m17.add_nuclide("Ar40", 9.960350e-01)
