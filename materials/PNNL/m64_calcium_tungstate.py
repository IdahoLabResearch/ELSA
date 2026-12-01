# 64 - Calcium Tungstate
# Density and formula from https://physics.nist.gov/cgi-bin/Star/compos.pl?matno=133 and https://www.surfacenet.de/calcium-tungstate.html

from elsa import EMaterial

m64 = EMaterial(name="Calcium Tungstate", color=(12, 210, 50))
m64.set_density("g/cm3", 7.900000)
m64.add_nuclide("Ca40", 1.615683e-01)
m64.add_nuclide("Ca42", 1.078333e-03)
m64.add_nuclide("Ca43", 2.250000e-04)
m64.add_nuclide("Ca44", 3.476667e-03)
m64.add_nuclide("Ca46", 6.666667e-06)
m64.add_nuclide("Ca48", 3.116667e-04)
m64.add_nuclide("W180", 2.000000e-04)
m64.add_nuclide("W182", 4.416667e-02)
m64.add_nuclide("W183", 2.385000e-02)
m64.add_nuclide("W184", 5.106667e-02)
m64.add_nuclide("W186", 4.738333e-02)
m64.add_nuclide("O16", 6.650467e-01)
m64.add_nuclide("O17", 2.533333e-04)
m64.add_nuclide("O18", 1.366667e-03)
