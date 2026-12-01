# 136 - Fiberglass, Type E
# Composition from Fiberglass Compositions and Their Comparative Properties in Handbook of Reinforcement for Plastics, JV Milewski and HS Katz, 1987 available at https://www.scribd.com/document/362989801/glass-strength-and-properties-pdf
# Average density also from http://www.matweb.com/search/datasheet.aspx?MatGUID=d9c18047c49147a2a7c0b0bb1743e812
# Also see https://www.build-on-prince.com/glass-fiber.html which gives density of 2.54. Density is for the fiber only.  In a composite material, the volume fractions for fiber and the polymer must also be taken into account.
# See Tables 12-26, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for resins used to bond fiberglass.

from elsa import EMaterial

m136 = EMaterial(name="Fiberglass, Type E", color=(169, 240, 1))
m136.set_density("g/cm3", 2.570000)
m136.add_nuclide("B10", 8.705943e-03)
m136.add_nuclide("B11", 3.504252e-02)
m136.add_nuclide("O16", 6.104818e-01)
m136.add_nuclide("O17", 2.325482e-04)
m136.add_nuclide("O18", 1.254536e-03)
m136.add_nuclide("F19", 5.345307e-03)
m136.add_nuclide("Na23", 6.553280e-03)
m136.add_nuclide("Mg24", 9.950881e-03)
m136.add_nuclide("Mg25", 1.259765e-03)
m136.add_nuclide("Mg26", 1.387001e-03)
m136.add_nuclide("Al27", 5.577299e-02)
m136.add_nuclide("Si28", 1.683364e-01)
m136.add_nuclide("Si29", 8.551622e-03)
m136.add_nuclide("Si30", 5.643888e-03)
m136.add_nuclide("K39", 4.021573e-03)
m136.add_nuclide("K40", 5.045397e-07)
m136.add_nuclide("K41", 2.902267e-04)
m136.add_nuclide("Ca40", 7.197347e-02)
m136.add_nuclide("Ca42", 4.803627e-04)
m136.add_nuclide("Ca43", 1.002302e-04)
m136.add_nuclide("Ca44", 1.548743e-03)
m136.add_nuclide("Ca46", 2.969785e-06)
m136.add_nuclide("Ca48", 1.388374e-04)
m136.add_nuclide("Ti46", 1.573285e-04)
m136.add_nuclide("Ti47", 1.418817e-04)
m136.add_nuclide("Ti48", 1.405850e-03)
m136.add_nuclide("Ti49", 1.031694e-04)
m136.add_nuclide("Ti50", 9.878325e-05)
m136.add_nuclide("Fe54", 5.947430e-05)
m136.add_nuclide("Fe56", 9.336193e-04)
m136.add_nuclide("Fe57", 2.156134e-05)
m136.add_nuclide("Fe58", 2.869419e-06)
