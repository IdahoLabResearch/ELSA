# 207 - Magnesium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=012.

from elsa import EMaterial

m207 = EMaterial(name="Magnesium", color=(43, 38, 33))
m207.set_density("g/cm3", 1.740000)
m207.add_nuclide("Mg24", 7.899000e-01)
m207.add_nuclide("Mg25", 1.000000e-01)
m207.add_nuclide("Mg26", 1.101000e-01)
