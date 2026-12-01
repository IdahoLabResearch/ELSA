# 378 - Uranium Trioxide
# Formula from NIH PubChempubchem.ncbi.nlm.nih.gov
# Density from https://ibilabs.com and https://www.webelements.com
# Additional reference B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’

from elsa import EMaterial

m378 = EMaterial(name="Uranium Trioxide", color=(255, 40, 40))
m378.set_density("g/cm3", 7.290000)
m378.add_nuclide("O16", 7.481775e-01)
m378.add_nuclide("O17", 2.850000e-04)
m378.add_nuclide("O18", 1.537500e-03)
m378.add_nuclide("U234", 6.786720e-05)
m378.add_nuclide("U235", 7.592988e-03)
m378.add_nuclide("U236", 3.477953e-05)
m378.add_nuclide("U238", 2.423044e-01)
