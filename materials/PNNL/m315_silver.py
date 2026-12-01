# 315 - Silver
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=047.

from elsa import EMaterial

m315 = EMaterial(name="Silver", color=(178, 51, 195))
m315.set_density("g/cm3", 10.500000)
m315.add_nuclide("Ag107", 5.183900e-01)
m315.add_nuclide("Ag109", 4.816100e-01)
