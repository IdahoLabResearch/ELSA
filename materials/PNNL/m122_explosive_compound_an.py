# 122 - Explosive compound, AN
# AN = Ammonium Nitrate,  Abbreviation and formula from p.12 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, Inc., New York, 1993.
# Formula and density (1.72 g/cm3) from CRC Handbook of Chemistry and Physics, 89th edition, Page 4-47
# http://en.wikipedia.org/wiki/Ammonium_nitrate.
# Also density = 1.72 g/cm3 at http://www.matweb.com/search/DataSheet.aspx?MatGUID=646f6adaf15e46d48ff2d9a3a8311da0.

from elsa import EMaterial

m122 = EMaterial(name="Explosive compound, AN", color=(167, 180, 74))
m122.set_density("g/cm3", 1.720000)
m122.add_nuclide("H1", 4.443933e-01)
m122.add_nuclide("H2", 5.111111e-05)
m122.add_nuclide("N14", 2.214133e-01)
m122.add_nuclide("N15", 8.088889e-04)
m122.add_nuclide("O16", 3.325233e-01)
m122.add_nuclide("O17", 1.266667e-04)
m122.add_nuclide("O18", 6.833333e-04)
