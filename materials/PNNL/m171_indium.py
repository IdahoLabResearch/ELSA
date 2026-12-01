# 171 - Indium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=049.

from elsa import EMaterial

m171 = EMaterial(name="Indium", color=(166, 1, 69))
m171.set_density("g/cm3", 7.310000)
m171.add_nuclide("In113", 4.290000e-02)
m171.add_nuclide("In115", 9.571000e-01)
