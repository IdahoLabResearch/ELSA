# 85 - Coal, Lignite
# Weight fractions from Handbook of Coal Analysis by Janes G Speight, 2015 John Wiley & Sons, and Table 4.1 of Handbook of Petroleum Analysis by James G. Speight, 2001, John Wiley and Sons, ISBN 0-471-36167-4 on Knovel Database.
# Density = 1.1 to 1.4 g/cm3 and bulk density = 0.64 to 0.87 g/cm3 for piled coal in Table 6.1.5 of  Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone and T. Baumeister III, 10th edition.

from elsa import EMaterial

m85 = EMaterial(name="Coal, Lignite", color=(6, 6, 6))
m85.set_density("g/cm3", 0.750000)
m85.add_nuclide("H1", 3.574546e-01)
m85.add_nuclide("H2", 4.111201e-05)
m85.add_nuclide("C12", 5.137704e-01)
m85.add_nuclide("C13", 5.556801e-03)
m85.add_nuclide("N14", 7.323661e-03)
m85.add_nuclide("N15", 2.675552e-05)
m85.add_nuclide("O16", 1.139438e-01)
m85.add_nuclide("O17", 4.340411e-05)
m85.add_nuclide("O18", 2.341538e-04)
m85.add_nuclide("S32", 1.524879e-03)
m85.add_nuclide("S33", 1.203979e-05)
m85.add_nuclide("S34", 6.822545e-05)
m85.add_nuclide("S36", 1.605305e-07)
