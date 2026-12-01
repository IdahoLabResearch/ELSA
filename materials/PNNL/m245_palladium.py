# 245 - Palladium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=046.

from elsa import EMaterial

m245 = EMaterial(name="Palladium", color=(172, 162, 100))
m245.set_density("g/cm3", 12.020000)
m245.add_nuclide("Pd102", 1.020000e-02)
m245.add_nuclide("Pd104", 1.114000e-01)
m245.add_nuclide("Pd105", 2.233000e-01)
m245.add_nuclide("Pd106", 2.733000e-01)
m245.add_nuclide("Pd108", 2.646000e-01)
m245.add_nuclide("Pd110", 1.172000e-01)
