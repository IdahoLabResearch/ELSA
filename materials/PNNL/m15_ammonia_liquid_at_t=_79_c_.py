# 15 - Ammonia (liquid at T= -79 C)
# Weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=108.
# Density = 0.771 at T = -79C from Table 51.11 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# At room temperature, ammonia is a gas with density = 8.26019e-04 (http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=108).

from elsa import EMaterial

m15 = EMaterial(name="Ammonia (liquid at T= -79 C)", color=(201, 1, 38))
m15.set_density("g/cm3", 0.771000)
m15.add_nuclide("H1", 7.499138e-01)
m15.add_nuclide("H2", 8.625000e-05)
m15.add_nuclide("N14", 2.490900e-01)
m15.add_nuclide("N15", 9.100000e-04)
