# 100 - Concrete, MO
# Density = 5.2 to 5.8 g/cm3 and weight fractions from Tables 51.93 and 51.95 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C.R. Tipton, 1960.

from elsa import EMaterial

m100 = EMaterial(name="Concrete, MO", color=(108, 176, 108))
m100.set_density("g/cm3", 5.500000)
m100.add_nuclide("H1", 1.875316e-01)
m100.add_nuclide("H2", 2.156861e-05)
m100.add_nuclide("O16", 1.414474e-01)
m100.add_nuclide("O17", 5.388095e-05)
m100.add_nuclide("O18", 2.906736e-04)
m100.add_nuclide("Mg24", 4.546460e-02)
m100.add_nuclide("Mg25", 5.755741e-03)
m100.add_nuclide("Mg26", 6.337071e-03)
m100.add_nuclide("Mn55", 2.752903e-03)
m100.add_nuclide("Cl35", 1.050395e-02)
m100.add_nuclide("Cl37", 3.360822e-03)
m100.add_nuclide("Fe54", 3.486424e-02)
m100.add_nuclide("Fe56", 5.472941e-01)
m100.add_nuclide("Fe57", 1.263941e-02)
m100.add_nuclide("Fe58", 1.682073e-03)
