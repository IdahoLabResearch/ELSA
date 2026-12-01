# 124 - Explosive compound, HMX
# Abbreviation, names, and formula from p. 6 of Modern Methods and Applications in Analysis of Explosives Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, Inc., New York, 1993.
# Density = 1.89 g/cm3 from Table 7.1 of Explosive Effects and Applications by J. A. Zudas, et al, Springer, 2002.
# Also see http://en.wikipedia.org/wiki/HMX.

from elsa import EMaterial

m124 = EMaterial(name="Explosive compound, HMX", color=(31, 177, 242))
m124.set_density("g/cm3", 1.910000)
m124.add_nuclide("H1", 2.856814e-01)
m124.add_nuclide("H2", 3.285714e-05)
m124.add_nuclide("C12", 1.413286e-01)
m124.add_nuclide("C13", 1.528571e-03)
m124.add_nuclide("N14", 2.846743e-01)
m124.add_nuclide("N15", 1.040000e-03)
m124.add_nuclide("O16", 2.850200e-01)
m124.add_nuclide("O17", 1.085714e-04)
m124.add_nuclide("O18", 5.857143e-04)
