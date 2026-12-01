# 3 - Acetylene
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=101.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 3-6.

from elsa import EMaterial

m3 = EMaterial(name="Acetylene", color=(66, 82, 88))
m3.set_density("g/cm3", 0.001097)
m3.add_nuclide("H1", 4.999425e-01)
m3.add_nuclide("H2", 5.750000e-05)
m3.add_nuclide("C12", 4.946500e-01)
m3.add_nuclide("C13", 5.350000e-03)
