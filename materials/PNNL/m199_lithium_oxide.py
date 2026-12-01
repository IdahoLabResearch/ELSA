# 199 - Lithium Oxide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=188.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-72.
# MatWeb Material Property Data www.matweb.com lists density of 2.013 g/cm3.

from elsa import EMaterial

m199 = EMaterial(name="Lithium Oxide", color=(0, 110, 237))
m199.set_density("g/cm3", 2.013000)
m199.add_nuclide("Li6", 5.060000e-02)
m199.add_nuclide("Li7", 6.160667e-01)
m199.add_nuclide("O16", 3.325233e-01)
m199.add_nuclide("O17", 1.266667e-04)
m199.add_nuclide("O18", 6.833333e-04)
