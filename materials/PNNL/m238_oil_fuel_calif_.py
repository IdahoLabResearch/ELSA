# 238 - Oil, Fuel (Calif.)
# Density and weight fractions from Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, 10th edition, 1966.

from elsa import EMaterial

m238 = EMaterial(name="Oil, Fuel (Calif.)", color=(93, 157, 227))
m238.set_density("g/cm3", 0.955000)
m238.add_nuclide("H1", 6.336981e-01)
m238.add_nuclide("H2", 7.288366e-05)
m238.add_nuclide("C12", 3.604607e-01)
m238.add_nuclide("C13", 3.898645e-03)
m238.add_nuclide("S32", 1.775996e-03)
m238.add_nuclide("S33", 1.402250e-05)
m238.add_nuclide("S34", 7.946082e-05)
m238.add_nuclide("S36", 1.869666e-07)
