# 189 - Lead
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=082.

from elsa import EMaterial

m189 = EMaterial(name="Lead", color=(0, 198, 0))
m189.set_density("g/cm3", 11.350000)
m189.add_nuclide("Pb204", 1.400000e-02)
m189.add_nuclide("Pb206", 2.410000e-01)
m189.add_nuclide("Pb207", 2.210000e-01)
m189.add_nuclide("Pb208", 5.240000e-01)
