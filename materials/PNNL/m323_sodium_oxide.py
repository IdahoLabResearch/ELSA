# 323 - Sodium Oxide
# Formula and density from CRC Handbook of Chemistry and Physics, 89th edition, page 4-91, and from Table 51.11 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# MatWeb.com and AmericanElememts.com list density of 2.27 g/cm3.
# NIH PubChem and CRC 100th edition list density of 2.3 g/cm3.

from elsa import EMaterial

m323 = EMaterial(name="Sodium Oxide", color=(250, 184, 9))
m323.set_density("g/cm3", 2.270000)
m323.add_nuclide("O16", 3.325233e-01)
m323.add_nuclide("O17", 1.266667e-04)
m323.add_nuclide("O18", 6.833333e-04)
m323.add_nuclide("Na23", 6.666667e-01)
