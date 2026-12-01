# 212 - Melamine Formaldehyde
# Density and formula from Table 51.2 of Reactor Handbook 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m212 = EMaterial(name="Melamine Formaldehyde", color=(90, 35, 199))
m212.set_density("g/cm3", 1.350000)
m212.add_nuclide("H1", 3.888442e-01)
m212.add_nuclide("H2", 4.472222e-05)
m212.add_nuclide("C12", 2.748056e-01)
m212.add_nuclide("C13", 2.972222e-03)
m212.add_nuclide("N14", 3.321200e-01)
m212.add_nuclide("N15", 1.213333e-03)
