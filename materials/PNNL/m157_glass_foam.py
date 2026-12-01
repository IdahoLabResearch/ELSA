# 157 - Glass, Foam
# Criticality Handbook, Volume I, ARH-600, Page II.F.1-3. (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf)

from elsa import EMaterial

m157 = EMaterial(name="Glass, Foam", color=(223, 116, 179))
m157.set_density("g/cm3", 0.128000)
m157.add_nuclide("H1", 1.871487e-02)
m157.add_nuclide("H2", 2.152458e-06)
m157.add_nuclide("B10", 5.207924e-03)
m157.add_nuclide("B11", 2.096255e-02)
m157.add_nuclide("O16", 6.281560e-01)
m157.add_nuclide("O17", 2.392807e-04)
m157.add_nuclide("O18", 1.290857e-03)
m157.add_nuclide("Na23", 1.321228e-01)
m157.add_nuclide("Si28", 1.728445e-01)
m157.add_nuclide("Si29", 8.780636e-03)
m157.add_nuclide("Si30", 5.795032e-03)
m157.add_nuclide("S32", 5.588553e-03)
m157.add_nuclide("S33", 4.412480e-05)
m157.add_nuclide("S34", 2.500405e-04)
m157.add_nuclide("S36", 5.883307e-07)
