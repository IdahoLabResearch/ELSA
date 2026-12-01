# 137 - Fiberglass, Type R
# Composition from Fiberglass Compositions and Their Comparative Properties in Handbook of Reinforcement for Plastics, JV Milewski and HS Katz, 1987 available at https://www.scribd.com/document/362989801/glass-strength-and-properties-pdf
# Density from https://www.build-on-prince.com/glass-fiber.html.
# Density is for the fiber only.  In a composite material, the volume fractions for fiber and the polymer must also be taken into account.
# See Tables 12-26, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for resins used to bond fiberglass.

from elsa import EMaterial

m137 = EMaterial(name="Fiberglass, Type R", color=(111, 19, 236))
m137.set_density("g/cm3", 2.520000)
m137.add_nuclide("O16", 6.269508e-01)
m137.add_nuclide("O17", 2.388216e-04)
m137.add_nuclide("O18", 1.288380e-03)
m137.add_nuclide("Mg24", 2.429337e-02)
m137.add_nuclide("Mg25", 3.075500e-03)
m137.add_nuclide("Mg26", 3.386126e-03)
m137.add_nuclide("Al27", 1.013090e-01)
m137.add_nuclide("Si28", 1.902579e-01)
m137.add_nuclide("Si29", 9.665249e-03)
m137.add_nuclide("Si30", 6.378858e-03)
m137.add_nuclide("Ca40", 3.214176e-02)
m137.add_nuclide("Ca42", 2.145193e-04)
m137.add_nuclide("Ca43", 4.476060e-05)
m137.add_nuclide("Ca44", 6.916342e-04)
m137.add_nuclide("Ca46", 1.326240e-06)
m137.add_nuclide("Ca48", 6.200172e-05)
