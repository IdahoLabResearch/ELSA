# 192 - Lithium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=003.

from elsa import EMaterial

m192 = EMaterial(name="Lithium", color=(4, 119, 241))
m192.set_density("g/cm3", 0.534000)
m192.add_nuclide("Li6", 7.590000e-02)
m192.add_nuclide("Li7", 9.241000e-01)
