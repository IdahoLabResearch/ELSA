# 123 - Explosive compound, EGDN
# Abbreviation and formula from p. 11 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, New York, 1993.
# Formula and density from CRC Handbook of Chemistry and Physics, 89th edition, page 3-232.
# Also see http://en.wikipedia.org/wiki/EGDN
# https://pubs.acs.org/doi/pdf/10.1021/ie50203a027 for average density of 14.9

from elsa import EMaterial

m123 = EMaterial(name="Explosive compound, EGDN", color=(69, 103, 199))
m123.set_density("g/cm3", 1.490000)
m123.add_nuclide("H1", 2.856814e-01)
m123.add_nuclide("H2", 3.285714e-05)
m123.add_nuclide("C12", 1.413286e-01)
m123.add_nuclide("C13", 1.528571e-03)
m123.add_nuclide("N14", 1.423371e-01)
m123.add_nuclide("N15", 5.200000e-04)
m123.add_nuclide("O16", 4.275300e-01)
m123.add_nuclide("O17", 1.628571e-04)
m123.add_nuclide("O18", 8.785714e-04)
