# 176 - Iron, Cast (gray)
# Weight fractions from Table 51.40, and density from Table 51.41 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m176 = EMaterial(name="Iron, Cast (gray)", color=(88, 138, 138))
m176.set_density("g/cm3", 7.150000)
m176.add_nuclide("C12", 1.356377e-01)
m176.add_nuclide("C13", 1.467020e-03)
m176.add_nuclide("Si28", 4.135008e-02)
m176.add_nuclide("Si29", 2.100616e-03)
m176.add_nuclide("Si30", 1.386362e-03)
m176.add_nuclide("P31", 4.691000e-03)
m176.add_nuclide("S32", 1.434666e-03)
m176.add_nuclide("S33", 1.132751e-05)
m176.add_nuclide("S34", 6.418920e-05)
m176.add_nuclide("S36", 1.510334e-07)
m176.add_nuclide("Mn55", 5.730313e-03)
m176.add_nuclide("Fe54", 4.711810e-02)
m176.add_nuclide("Fe56", 7.396534e-01)
m176.add_nuclide("Fe57", 1.708182e-02)
m176.add_nuclide("Fe58", 2.273277e-03)
