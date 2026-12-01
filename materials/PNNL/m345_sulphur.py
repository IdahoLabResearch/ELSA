# 345 - Sulphur
# Density from https://physics.nist.gov/cgi-bin/Star/compos.pl?mode=text&matno=016

from elsa import EMaterial

m345 = EMaterial(name="Sulphur", color=(155, 152, 242))
m345.set_density("g/cm3", 2.000000)
m345.add_nuclide("S32", 9.499000e-01)
m345.add_nuclide("S33", 7.500000e-03)
m345.add_nuclide("S34", 4.250000e-02)
m345.add_nuclide("S36", 1.000000e-04)
