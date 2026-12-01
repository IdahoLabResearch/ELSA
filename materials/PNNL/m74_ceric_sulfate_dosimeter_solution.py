# 74 - Ceric Sulfate Dosimeter Solution
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=139.

from elsa import EMaterial

m74 = EMaterial(name="Ceric Sulfate Dosimeter Solution", color=(1, 162, 124))
m74.set_density("g/cm3", 1.030000)
m74.add_nuclide("H1", 6.590037e-01)
m74.add_nuclide("H2", 7.579415e-05)
m74.add_nuclide("N14", 3.513639e-04)
m74.add_nuclide("N15", 1.283637e-06)
m74.add_nuclide("O16", 3.368428e-01)
m74.add_nuclide("O17", 1.283121e-04)
m74.add_nuclide("O18", 6.922098e-04)
m74.add_nuclide("S32", 2.675220e-03)
m74.add_nuclide("S33", 2.112238e-05)
m74.add_nuclide("S34", 1.196935e-04)
m74.add_nuclide("S36", 2.816318e-07)
m74.add_nuclide("Ce136", 1.631258e-07)
m74.add_nuclide("Ce138", 2.213220e-07)
m74.add_nuclide("Ce140", 7.799175e-05)
m74.add_nuclide("Ce142", 9.799890e-06)
