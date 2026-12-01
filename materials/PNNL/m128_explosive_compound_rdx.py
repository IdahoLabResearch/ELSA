# 128 - Explosive compound, RDX
# Abbreviation and formula from p.5 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, Inc., New York, 1993.
# Density = 1.82 g/cm3 from Yaws' Handbook of Physical Properties for Hydrocarbons and Chemicals, by C. L. Yaws, Knovel, 2008.
# Density = 1.77 g/cm3 in Table 7.1 of Explosive Effects and Applications, J. A. Zudas, et al, Springer, 2002.

from elsa import EMaterial

m128 = EMaterial(name="Explosive compound, RDX", color=(65, 228, 130))
m128.set_density("g/cm3", 1.858000)
m128.add_nuclide("H1", 2.856814e-01)
m128.add_nuclide("H2", 3.285714e-05)
m128.add_nuclide("C12", 1.413286e-01)
m128.add_nuclide("C13", 1.528571e-03)
m128.add_nuclide("N14", 2.846743e-01)
m128.add_nuclide("N15", 1.040000e-03)
m128.add_nuclide("O16", 2.850200e-01)
m128.add_nuclide("O17", 1.085714e-04)
m128.add_nuclide("O18", 5.857143e-04)
