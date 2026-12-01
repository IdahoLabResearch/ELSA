# 175 - Iron, Armco Ingot
# Weight fractions from Table 51.40, and density from Table 51.41 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m175 = EMaterial(name="Iron, Armco Ingot", color=(96, 146, 146))
m175.set_density("g/cm3", 7.866000)
m175.add_nuclide("C12", 5.501134e-04)
m175.add_nuclide("C13", 5.949877e-06)
m175.add_nuclide("O16", 3.817157e-03)
m175.add_nuclide("O17", 1.454053e-06)
m175.add_nuclide("O18", 7.844234e-06)
m175.add_nuclide("P31", 8.984290e-05)
m175.add_nuclide("S32", 4.121549e-04)
m175.add_nuclide("S33", 3.254197e-06)
m175.add_nuclide("S34", 1.844045e-05)
m175.add_nuclide("S36", 4.338930e-08)
m175.add_nuclide("Mn55", 1.722199e-04)
m175.add_nuclide("Fe54", 5.815316e-02)
m175.add_nuclide("Fe56", 9.128803e-01)
m175.add_nuclide("Fe57", 2.108239e-02)
m175.add_nuclide("Fe58", 2.805679e-03)
