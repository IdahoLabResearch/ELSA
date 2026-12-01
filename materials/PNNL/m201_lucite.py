# 201 - Lucite
# Density = 1.19 g/cm3 from physics.nist.gov/cgi-bin/Star/compos.pl?matno=223.

from elsa import EMaterial

m201 = EMaterial(name="Lucite", color=(150, 62, 241))
m201.set_density("g/cm3", 1.190000)
m201.add_nuclide("H1", 5.332720e-01)
m201.add_nuclide("H2", 6.133333e-05)
m201.add_nuclide("C12", 3.297667e-01)
m201.add_nuclide("C13", 3.566667e-03)
m201.add_nuclide("O16", 1.330093e-01)
m201.add_nuclide("O17", 5.066667e-05)
m201.add_nuclide("O18", 2.733333e-04)
