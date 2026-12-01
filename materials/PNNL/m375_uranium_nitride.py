# 375 - Uranium Nitride
# Formula from NIH PubChempubchem.ncbi.nlm.nih.gov, B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’
# Density from https://www.webelements.com

from elsa import EMaterial

m375 = EMaterial(name="Uranium Nitride", color=(225, 18, 18))
m375.set_density("g/cm3", 14.310000)
m375.add_nuclide("N14", 4.981800e-01)
m375.add_nuclide("N15", 1.820000e-03)
m375.add_nuclide("U234", 1.357344e-04)
m375.add_nuclide("U235", 1.518598e-02)
m375.add_nuclide("U236", 6.955906e-05)
m375.add_nuclide("U238", 4.846087e-01)
