# 120 - Ethylene
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=155.
# Formula and density (0.5678 g/cm3) in CRC Handbook of Chemistry and Physics, 89th edition, page 3-244.

from elsa import EMaterial

m120 = EMaterial(name="Ethylene", color=(151, 240, 50))
m120.set_density("g/cm3", 0.001175)
m120.add_nuclide("H1", 6.665900e-01)
m120.add_nuclide("H2", 7.666667e-05)
m120.add_nuclide("C12", 3.297667e-01)
m120.add_nuclide("C13", 3.566667e-03)
