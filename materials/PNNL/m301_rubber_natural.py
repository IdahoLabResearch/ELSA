# 301 - Rubber, Natural
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=243.
# Formula from Table 51.11 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Halcyon Agri says natural rubber is made of polyisoprene (different isomers of isoprene).

from elsa import EMaterial

m301 = EMaterial(name="Rubber, Natural", color=(75, 53, 154))
m301.set_density("g/cm3", 0.920000)
m301.add_nuclide("H1", 6.153138e-01)
m301.add_nuclide("H2", 7.076923e-05)
m301.add_nuclide("C12", 3.805000e-01)
m301.add_nuclide("C13", 4.115385e-03)
