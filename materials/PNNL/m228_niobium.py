# 228 - Niobium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=041.
# MatWeb Material Property Data www.matweb.com lists density of 8.60 g/cm3.

from elsa import EMaterial

m228 = EMaterial(name="Niobium", color=(80, 254, 38))
m228.set_density("g/cm3", 8.570000)
m228.add_nuclide("Nb93", 1.000000e00)
