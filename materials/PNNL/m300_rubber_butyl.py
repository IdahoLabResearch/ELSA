# 300 - Rubber, Butyl
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=242.

from elsa import EMaterial

m300 = EMaterial(name="Rubber, Butyl", color=(74, 135, 30))
m300.set_density("g/cm3", 0.920000)
m300.add_nuclide("H1", 6.665900e-01)
m300.add_nuclide("H2", 7.666667e-05)
m300.add_nuclide("C12", 3.297667e-01)
m300.add_nuclide("C13", 3.566667e-03)
