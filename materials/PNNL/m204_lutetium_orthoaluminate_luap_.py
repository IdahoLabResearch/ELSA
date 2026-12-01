# 204 - Lutetium Orthoaluminate (LuAP)
# Density from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# 'Luminescence properties and scintillation mechanisms of cerium- and praseodymium-doped lutetium orthoaluminate', C Dujardin et. al., Journal of Physics: Condensed Matter, Vol. 9, #24, June 1997.

from elsa import EMaterial

m204 = EMaterial(name="Lutetium Orthoaluminate (LuAP)", color=(53, 215, 31))
m204.set_density("g/cm3", 8.400000)
m204.add_nuclide("O16", 5.985420e-01)
m204.add_nuclide("O17", 2.280000e-04)
m204.add_nuclide("O18", 1.230000e-03)
m204.add_nuclide("Al27", 2.000000e-01)
m204.add_nuclide("Lu175", 1.948020e-01)
m204.add_nuclide("Lu176", 5.198000e-03)
