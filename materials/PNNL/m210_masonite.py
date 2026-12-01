# 210 - Masonite
# Masonite is a type of hardboard (en.wikipedia.org/wiki/Masonite).
# Table 51.114 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960) Masonite is produced from by-product wood chips reduced to cellulose fibers by high-pressure steam so cellulose (C6H10O5) is used for the formula.  Density = 1.3 g/cm3 from this ref.
# Density also from page II.F.1-5 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).
# www.hudsonhighland.com/fiberboardchart.htm lists the average density of Masonite as about 79 to 80 lb/ft3, which averages to 1.27 g/cm3.

from elsa import EMaterial

m210 = EMaterial(name="Masonite", color=(240, 110, 173))
m210.set_density("g/cm3", 1.300000)
m210.add_nuclide("H1", 4.761357e-01)
m210.add_nuclide("H2", 5.476190e-05)
m210.add_nuclide("C12", 2.826571e-01)
m210.add_nuclide("C13", 3.057143e-03)
m210.add_nuclide("O16", 2.375167e-01)
m210.add_nuclide("O17", 9.047619e-05)
m210.add_nuclide("O18", 4.880952e-04)
