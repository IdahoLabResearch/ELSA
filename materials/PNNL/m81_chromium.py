# 81 - Chromium
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=024.

from elsa import EMaterial

m81 = EMaterial(name="Chromium", color=(238, 159, 224))
m81.set_density("g/cm3", 7.180000)
m81.add_nuclide("Cr50", 4.345000e-02)
m81.add_nuclide("Cr52", 8.378900e-01)
m81.add_nuclide("Cr53", 9.501000e-02)
m81.add_nuclide("Cr54", 2.365000e-02)
