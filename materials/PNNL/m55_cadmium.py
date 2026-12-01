# 55 - Cadmium
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=048.

from elsa import EMaterial

m55 = EMaterial(name="Cadmium", color=(65, 7, 165))
m55.set_density("g/cm3", 8.650000)
m55.add_nuclide("Cd106", 1.250000e-02)
m55.add_nuclide("Cd108", 8.900000e-03)
m55.add_nuclide("Cd110", 1.249000e-01)
m55.add_nuclide("Cd111", 1.280000e-01)
m55.add_nuclide("Cd112", 2.413000e-01)
m55.add_nuclide("Cd113", 1.222000e-01)
m55.add_nuclide("Cd114", 2.873000e-01)
m55.add_nuclide("Cd116", 7.490000e-02)
