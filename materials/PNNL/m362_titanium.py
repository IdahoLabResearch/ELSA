# 362 - Titanium
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=022.

from elsa import EMaterial

m362 = EMaterial(name="Titanium", color=(82, 0, 172))
m362.set_density("g/cm3", 4.540000)
m362.add_nuclide("Ti46", 8.250000e-02)
m362.add_nuclide("Ti47", 7.440000e-02)
m362.add_nuclide("Ti48", 7.372000e-01)
m362.add_nuclide("Ti49", 5.410000e-02)
m362.add_nuclide("Ti50", 5.180000e-02)
