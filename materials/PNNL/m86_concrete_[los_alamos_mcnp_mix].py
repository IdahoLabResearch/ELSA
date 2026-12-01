# 86 - Concrete [Los Alamos (MCNP) Mix]
# Data from page 135 of  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.

from elsa import EMaterial

m86 = EMaterial(name="Concrete [Los Alamos (MCNP) Mix]", color=(68, 136, 68))
m86.set_density("g/cm3", 2.250000)
m86.add_nuclide("H1", 8.472596e-02)
m86.add_nuclide("H2", 9.744606e-06)
m86.add_nuclide("O16", 6.026099e-01)
m86.add_nuclide("O17", 2.295496e-04)
m86.add_nuclide("O18", 1.238360e-03)
m86.add_nuclide("Si28", 2.231102e-01)
m86.add_nuclide("Si29", 1.133417e-02)
m86.add_nuclide("Si30", 7.480311e-03)
m86.add_nuclide("Al27", 2.484225e-02)
m86.add_nuclide("Na23", 1.252341e-02)
m86.add_nuclide("Ca40", 2.641028e-02)
m86.add_nuclide("Ca42", 1.762665e-04)
m86.add_nuclide("Ca43", 3.677895e-05)
m86.add_nuclide("Ca44", 5.683028e-04)
m86.add_nuclide("Ca46", 1.089747e-06)
m86.add_nuclide("Ca48", 5.094565e-05)
m86.add_nuclide("Fe54", 2.719365e-04)
m86.add_nuclide("Fe56", 4.268821e-03)
m86.add_nuclide("Fe57", 9.858569e-05)
m86.add_nuclide("Fe58", 1.311995e-05)
