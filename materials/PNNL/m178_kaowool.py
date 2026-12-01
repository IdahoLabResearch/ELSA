# 178 - Kaowool
# Fibers in a Kaowool insulating blanket are made from Kaolinite, which is a naturally occurring clay mineral.
# The density of the Kaolinite fibers is 2.65 g/cm3 on p. II.F.1-4 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).  The density of the mineral is given as 2.16-2.68 g/cm3 at en.wikipedia.org/wiki/Kaolin, and 2.6 at www.galleries.com/Minerals/By_Name.htm
# The density of the fibers (2.65 g/cm3) must be multiplied by the volume fraction of the fibers to get the bulk density of the blanket.  Bulk densities range from 0.048 to 0.192 g/cm3 for five examples at MatWeb Material Property Data www.matweb.com/search/DataSheet.aspx?MatGUID=cb830e74bc69422aa560a7b57494955a.
# Density = 0.096 g/cm3 for one example of a Kaowool blanket at this reference, and this value is the closest to the average of the five values.  This reference also gives the composition for a Kaowool blanket.

from elsa import EMaterial

m178 = EMaterial(name="Kaowool", color=(193, 126, 114))
m178.set_density("g/cm3", 0.096000)
m178.add_nuclide("B10", 9.288434e-05)
m178.add_nuclide("B11", 3.738712e-04)
m178.add_nuclide("O16", 6.345551e-01)
m178.add_nuclide("O17", 2.417183e-04)
m178.add_nuclide("O18", 1.304007e-03)
m178.add_nuclide("Al27", 1.796436e-01)
m178.add_nuclide("Si28", 1.628150e-01)
m178.add_nuclide("Si29", 8.271126e-03)
m178.add_nuclide("Si30", 5.458767e-03)
m178.add_nuclide("Ca40", 3.519748e-04)
m178.add_nuclide("Ca42", 2.349137e-06)
m178.add_nuclide("Ca43", 4.901599e-07)
m178.add_nuclide("Ca44", 7.573879e-06)
m178.add_nuclide("Ca46", 1.452326e-08)
m178.add_nuclide("Ca48", 6.789623e-07)
m178.add_nuclide("Ti46", 3.573990e-04)
m178.add_nuclide("Ti47", 3.223089e-04)
m178.add_nuclide("Ti48", 3.193631e-03)
m178.add_nuclide("Ti49", 2.343671e-04)
m178.add_nuclide("Ti50", 2.244033e-04)
m178.add_nuclide("Fe54", 1.489807e-04)
m178.add_nuclide("Fe56", 2.338678e-03)
m178.add_nuclide("Fe57", 5.401027e-05)
m178.add_nuclide("Fe58", 7.187775e-06)
