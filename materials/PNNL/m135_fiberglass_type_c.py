# 135 - Fiberglass, Type C
# Composition from Fiberglass Compositions and Their Comparative Properties in Handbook of Reinforcement for Plastics, JV Milewski and HS Katz, 1987 available at https://www.scribd.com/document/362989801/glass-strength-and-properties-pdf
# Average density from http://www.matweb.com/search/datasheet.aspx?MatGUID=462fd1da8ad245b2ad40093889016448,
# https://www.build-on-prince.com/glass-fiber.html Density is 2.56 for the fiber only.  In a composite material, the volume fractions for fiber and the polymer must also be taken into account.
# See Tables 12-26, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for resins used to bond fiberglass.

from elsa import EMaterial

m135 = EMaterial(name="Fiberglass, Type C", color=(137, 175, 171))
m135.set_density("g/cm3", 2.540000)
m135.add_nuclide("B10", 6.971406e-03)
m135.add_nuclide("B11", 2.806079e-02)
m135.add_nuclide("O16", 6.084877e-01)
m135.add_nuclide("O17", 2.317886e-04)
m135.add_nuclide("O18", 1.250438e-03)
m135.add_nuclide("Na23", 5.247900e-02)
m135.add_nuclide("Mg24", 1.195207e-02)
m135.add_nuclide("Mg25", 1.513112e-03)
m135.add_nuclide("Mg26", 1.665936e-03)
m135.add_nuclide("Al27", 1.595038e-02)
m135.add_nuclide("Si28", 2.028195e-01)
m135.add_nuclide("Si29", 1.030339e-02)
m135.add_nuclide("Si30", 6.800017e-03)
m135.add_nuclide("S32", 2.409888e-04)
m135.add_nuclide("S33", 1.902744e-06)
m135.add_nuclide("S34", 1.078221e-05)
m135.add_nuclide("S36", 2.536992e-08)
m135.add_nuclide("Ca40", 4.919898e-02)
m135.add_nuclide("Ca42", 3.283620e-04)
m135.add_nuclide("Ca43", 6.851448e-05)
m135.add_nuclide("Ca44", 1.058676e-03)
m135.add_nuclide("Ca46", 2.030059e-06)
m135.add_nuclide("Ca48", 9.490524e-05)
m135.add_nuclide("Fe54", 2.977047e-05)
m135.add_nuclide("Fe56", 4.673327e-04)
m135.add_nuclide("Fe57", 1.079275e-05)
m135.add_nuclide("Fe58", 1.436317e-06)
