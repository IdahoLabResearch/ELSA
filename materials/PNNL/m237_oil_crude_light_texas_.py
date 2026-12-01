# 237 - Oil, Crude (Light, Texas)
# Density and weight fractions from Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, 10th edition, 1966.
# Density and composition for other domestic sources of crude oil listed in Table 7.1.8 of Mark's Handbook and in Table 51.97 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m237 = EMaterial(name="Oil, Crude (Light, Texas)", color=(195, 241, 209))
m237.set_density("g/cm3", 0.875000)
m237.add_nuclide("H1", 6.293050e-01)
m237.add_nuclide("H2", 7.237840e-05)
m237.add_nuclide("C12", 3.613224e-01)
m237.add_nuclide("C13", 3.907965e-03)
m237.add_nuclide("N14", 2.568204e-03)
m237.add_nuclide("N15", 9.382413e-06)
m237.add_nuclide("S32", 2.673663e-03)
m237.add_nuclide("S33", 2.111008e-05)
m237.add_nuclide("S34", 1.196238e-04)
m237.add_nuclide("S36", 2.814678e-07)
