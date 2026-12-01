# 306 - Sand
# Element weight fractions calculated based on 78.1 wt.% SiO2, 6.5% Al2O3, 1.9% Fe2O3, 2.8% CaCO3, 2.3% Na2O, 1.4% K2O, and 7.0% H2O from Table 51.62 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Density = 1.7 g/cm3 for normal sand (4 to 23 wt.% water) from www.matweb.com/search/DataSheet.aspx?MatGUID=ce6e6b2274534e35b6a14945e778e391.
# Use 1.65 g/cm3 for totally dry sand (www.matweb.com/search/DataSheet.aspx?MatGUID=18a1e365613b478f880e5506d6fb2ec1).
# Data for sand density is at www.simetric.co.uk/si_materials.htm, Table 51.61 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960, and at www.powderhandling.com.au/bulk-density-chart/.

from elsa import EMaterial

m306 = EMaterial(name="Sand", color=(24, 139, 236))
m306.set_density("g/cm3", 1.700000)
m306.add_nuclide("H1", 1.353861e-01)
m306.add_nuclide("H2", 1.557119e-05)
m306.add_nuclide("C12", 4.822233e-03)
m306.add_nuclide("C13", 5.215597e-05)
m306.add_nuclide("O16", 5.824707e-01)
m306.add_nuclide("O17", 2.218780e-04)
m306.add_nuclide("O18", 1.196974e-03)
m306.add_nuclide("Na23", 1.293202e-02)
m306.add_nuclide("Al27", 2.221519e-02)
m306.add_nuclide("Si28", 2.088734e-01)
m306.add_nuclide("Si29", 1.061093e-02)
m306.add_nuclide("Si30", 7.002986e-03)
m306.add_nuclide("K39", 4.830090e-03)
m306.add_nuclide("K40", 6.059747e-07)
m306.add_nuclide("K41", 3.485753e-04)
m306.add_nuclide("Ca40", 4.725309e-03)
m306.add_nuclide("Ca42", 3.153748e-05)
m306.add_nuclide("Ca43", 6.580463e-06)
m306.add_nuclide("Ca44", 1.016803e-04)
m306.add_nuclide("Ca46", 1.949767e-07)
m306.add_nuclide("Ca48", 9.115160e-06)
m306.add_nuclide("Fe54", 2.423473e-04)
m306.add_nuclide("Fe56", 3.804334e-03)
m306.add_nuclide("Fe57", 8.785867e-05)
m306.add_nuclide("Fe58", 1.169238e-05)
