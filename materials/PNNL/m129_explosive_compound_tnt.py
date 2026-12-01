# 129 - Explosive compound, TNT
# Name and formula from p.3 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, Inc., New York, 1993.
# Density = 1.654 g/cm3 from Knovel Critial Tables, 2nd edition, 2008.
# Density = 1.63 g/cm3 in Table 7.1 of Explosive Effects and Applications, J. A. Zudas, et al, Springer, 2002.

from elsa import EMaterial

m129 = EMaterial(name="Explosive compound, TNT", color=(136, 13, 146))
m129.set_density("g/cm3", 1.654000)
m129.add_nuclide("H1", 2.380679e-01)
m129.add_nuclide("H2", 2.738095e-05)
m129.add_nuclide("C12", 3.297667e-01)
m129.add_nuclide("C13", 3.566667e-03)
m129.add_nuclide("N14", 1.423371e-01)
m129.add_nuclide("N15", 5.200000e-04)
m129.add_nuclide("O16", 2.850200e-01)
m129.add_nuclide("O17", 1.085714e-04)
m129.add_nuclide("O18", 5.857143e-04)
