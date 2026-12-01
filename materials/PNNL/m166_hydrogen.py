# 166 - Hydrogen
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=001.

from elsa import EMaterial

m166 = EMaterial(name="Hydrogen", color=(208, 133, 44))
m166.set_density("g/cm3", 0.000084)
m166.add_nuclide("H1", 9.998850e-01)
m166.add_nuclide("H2", 1.150000e-04)
