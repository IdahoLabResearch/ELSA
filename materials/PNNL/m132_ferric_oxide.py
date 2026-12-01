# 132 - Ferric Oxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=157.
# Formula from Table 51.11 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m132 = EMaterial(name="Ferric Oxide", color=(56, 86, 86))
m132.set_density("g/cm3", 5.200000)
m132.add_nuclide("O16", 5.985420e-01)
m132.add_nuclide("O17", 2.280000e-04)
m132.add_nuclide("O18", 1.230000e-03)
m132.add_nuclide("Fe54", 2.338000e-02)
m132.add_nuclide("Fe56", 3.670160e-01)
m132.add_nuclide("Fe57", 8.476000e-03)
m132.add_nuclide("Fe58", 1.128000e-03)
