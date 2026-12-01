# 376 - Uranium Oxide
# Density and formula from https://ibilabs.com and https://www.webelements.com
# Note: density is listed as 8.3 in the following reference: B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.

from elsa import EMaterial

m376 = EMaterial(name="Uranium Oxide", color=(223, 14, 14))
m376.set_density("g/cm3", 8.380000)
m376.add_nuclide("O16", 7.255055e-01)
m376.add_nuclide("O17", 2.763636e-04)
m376.add_nuclide("O18", 1.490909e-03)
m376.add_nuclide("U234", 7.403694e-05)
m376.add_nuclide("U235", 8.283260e-03)
m376.add_nuclide("U236", 3.794131e-05)
m376.add_nuclide("U238", 2.643320e-01)
