# 165 - Helium, Natural
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=002.

from elsa import EMaterial

m165 = EMaterial(name="Helium, Natural", color=(136, 202, 131))
m165.set_density("g/cm3", 0.000166)
m165.add_nuclide("He3", 1.340000e-06)
m165.add_nuclide("He4", 9.999987e-01)
