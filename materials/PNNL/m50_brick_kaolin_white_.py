# 50 - Brick, Kaolin (white)
# Density = 2.1 g/cm3 and composition (52 wt% SiO2, 45.5% Al2O3, 0.6% Fe2O3, 1.7% TiO2, 0.2% MgO, and 0.1% CaO) from Tables 51.67 and 51.68 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Chapter 51, The Nuclear, Physical and Mechanical Properties of Shielding Materials, H.E. Hungerford.
# See Tables 12-6 and 12-7, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for other types of bricks.

from elsa import EMaterial

m50 = EMaterial(name="Brick, Kaolin (white)", color=(92, 0, 240))
m50.set_density("g/cm3", 2.100000)
m50.add_nuclide("O16", 6.341982e-01)
m50.add_nuclide("O17", 2.415824e-04)
m50.add_nuclide("O18", 1.303273e-03)
m50.add_nuclide("Mg24", 7.961480e-04)
m50.add_nuclide("Mg25", 1.007910e-04)
m50.add_nuclide("Mg26", 1.109709e-04)
m50.add_nuclide("Al27", 1.812635e-01)
m50.add_nuclide("Si28", 1.621040e-01)
m50.add_nuclide("Si29", 8.235012e-03)
m50.add_nuclide("Si30", 5.434932e-03)
m50.add_nuclide("Ca40", 3.511065e-04)
m50.add_nuclide("Ca42", 2.343342e-06)
m50.add_nuclide("Ca43", 4.889508e-07)
m50.add_nuclide("Ca44", 7.555195e-06)
m50.add_nuclide("Ca46", 1.448743e-08)
m50.add_nuclide("Ca48", 6.772874e-07)
m50.add_nuclide("Ti46", 3.566663e-04)
m50.add_nuclide("Ti47", 3.216482e-04)
m50.add_nuclide("Ti48", 3.187084e-03)
m50.add_nuclide("Ti49", 2.338866e-04)
m50.add_nuclide("Ti50", 2.239432e-04)
m50.add_nuclide("Fe54", 8.919915e-05)
m50.add_nuclide("Fe56", 1.400236e-03)
m50.add_nuclide("Fe57", 3.233755e-05)
m50.add_nuclide("Fe58", 4.303535e-06)
