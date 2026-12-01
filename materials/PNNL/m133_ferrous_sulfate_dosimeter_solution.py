# 133 - Ferrous Sulfate Dosimeter Solution
# Density and weight fractions from  http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=160.

from elsa import EMaterial

m133 = EMaterial(name="Ferrous Sulfate Dosimeter Solution", color=(60, 90, 90))
m133.set_density("g/cm3", 1.024000)
m133.add_nuclide("H1", 6.599343e-01)
m133.add_nuclide("H2", 7.590118e-05)
m133.add_nuclide("N14", 1.180255e-05)
m133.add_nuclide("N15", 4.311823e-08)
m133.add_nuclide("O16", 3.366550e-01)
m133.add_nuclide("O17", 1.282405e-04)
m133.add_nuclide("O18", 6.918239e-04)
m133.add_nuclide("Na23", 5.880639e-06)
m133.add_nuclide("S32", 2.360599e-03)
m133.add_nuclide("S33", 1.863827e-05)
m133.add_nuclide("S34", 1.056169e-04)
m133.add_nuclide("S36", 2.485103e-07)
m133.add_nuclide("Cl35", 4.464992e-06)
m133.add_nuclide("Cl37", 1.428609e-06)
m133.add_nuclide("Fe54", 3.473205e-07)
m133.add_nuclide("Fe56", 5.452189e-06)
m133.add_nuclide("Fe57", 1.259148e-07)
m133.add_nuclide("Fe58", 1.675695e-08)
