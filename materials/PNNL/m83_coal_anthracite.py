# 83 - Coal, Anthracite
# Weight fractions from Handbook of Coal Analysis by Janes G Speight, 2015 John Wiley & Sons, and Table 4.1 of Handbook of Petroleum Analysis by James G. Speight, 2001, John Wiley and Sons, ISBN 0-471-36167-4 on Knovel Database.
# Density = 1.4 to 1.8 g/cm3 and bulk density = 0.75 to 0.93 g/cm3 for piled coal in Table 6.1.5 of  Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone and T. Baumeister III, 10th edition.
# Density = 1.105 g/cm3 for broken coal and 1.506 for solid coal (http://www.simetric.co.uk/si_materials.htm).
# Density = 1.3 to 1.7 g/cm3, and bulk density = 0.75 to 0.93 g/cm3, in Table 51.65 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m83 = EMaterial(name="Coal, Anthracite", color=(0, 0, 0))
m83.set_density("g/cm3", 0.840000)
m83.add_nuclide("H1", 2.285781e-01)
m83.add_nuclide("H2", 2.628950e-05)
m83.add_nuclide("C12", 7.410132e-01)
m83.add_nuclide("C13", 8.014597e-03)
m83.add_nuclide("N14", 6.146689e-03)
m83.add_nuclide("N15", 2.245569e-05)
m83.add_nuclide("O16", 1.436726e-02)
m83.add_nuclide("O17", 5.472858e-06)
m83.add_nuclide("O18", 2.952463e-05)
m83.add_nuclide("S32", 1.706425e-03)
m83.add_nuclide("S33", 1.347319e-05)
m83.add_nuclide("S34", 7.634808e-05)
m83.add_nuclide("S36", 1.796425e-07)
