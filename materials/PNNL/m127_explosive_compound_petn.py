# 127 - Explosive compound, PETN
# https://en.wikipedia.org/wiki/Pentaerythritol_tetranitrate
# Abbreviation and formula from p. 9 - 10 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley, New York, 1993.
# Density = 1.773 g/cm3 from Knovel Critial Tables, 2nd edition, 2008.
# Density = 1.76 g/cm3 in Table 7.1 of Explosive Effects and Applications, J. A. Zudas, et al, Springer, 2002.

from elsa import EMaterial

m127 = EMaterial(name="Explosive compound, PETN", color=(236, 216, 64))
m127.set_density("g/cm3", 1.770000)
m127.add_nuclide("H1", 2.758303e-01)
m127.add_nuclide("H2", 3.172413e-05)
m127.add_nuclide("C12", 1.705692e-01)
m127.add_nuclide("C13", 1.844830e-03)
m127.add_nuclide("N14", 1.374289e-01)
m127.add_nuclide("N15", 5.020688e-04)
m127.add_nuclide("O16", 4.127875e-01)
m127.add_nuclide("O17", 1.572413e-04)
m127.add_nuclide("O18", 8.482757e-04)
