# 84 - Coal, Bituminous
# Weight fractions from Handbook of Coal Analysis by Janes G Speight, 2015 John Wiley & Sons, and Table 4.1 of Handbook of Petroleum Analysis by James G. Speight, 2001, John Wiley and Sons, ISBN 0-471-36167-4 on Knovel Database.
# Density = 1.2 to 1.5 g/cm3 and bulk density = 0.64 to 0.87 g/cm3 for piled coal in Table 6.1.5 of  Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone and T. Baumeister III, 10th edition.
# Density = 0.833 g/cm3 for broken coal and 1.346 for solid coal (http://www.simetric.co.uk/si_materials.htm).
# Density = 1.2 to 1.4 g/cm3, and bulk density =0.70 to 0.86 g/cm3, in Table 51.65 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m84 = EMaterial(name="Coal, Bituminous", color=(3, 3, 3))
m84.set_density("g/cm3", 0.750000)
m84.add_nuclide("H1", 4.213664e-01)
m84.add_nuclide("H2", 4.846271e-05)
m84.add_nuclide("C12", 5.279485e-01)
m84.add_nuclide("C13", 5.710148e-03)
m84.add_nuclide("N14", 8.633108e-03)
m84.add_nuclide("N15", 3.153932e-05)
m84.add_nuclide("O16", 3.310620e-02)
m84.add_nuclide("O17", 1.261100e-05)
m84.add_nuclide("O18", 6.803302e-05)
m84.add_nuclide("S32", 2.920974e-03)
m84.add_nuclide("S33", 2.306275e-05)
m84.add_nuclide("S34", 1.306889e-04)
m84.add_nuclide("S36", 3.075033e-07)
