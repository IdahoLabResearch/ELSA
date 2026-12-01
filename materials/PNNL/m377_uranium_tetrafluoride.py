# 377 - Uranium Tetrafluoride
# Density and formula from https://ibilabs.com, also
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’
# Density = 6.7 g/cm3 also on page 4-97 of CRC Handbook of Chemistry and Physics 89th Ed. (www.hbcpnetbase.com)
# en.wikipedia.org/wiki/Uranium_hexafluoride
# LA-10860-MS, Criticality Dimensions of Systems Containing 235U, 239Pu, and 233U by H. C. Paxton and N. L. Pruvost, 1986 revision issued July 1987, page 201.

from elsa import EMaterial

m377 = EMaterial(name="Uranium Tetrafluoride", color=(227, 23, 23))
m377.set_density("g/cm3", 6.700000)
m377.add_nuclide("F19", 8.000000e-01)
m377.add_nuclide("U234", 5.429376e-05)
m377.add_nuclide("U235", 6.074390e-03)
m377.add_nuclide("U236", 2.782363e-05)
m377.add_nuclide("U238", 1.938435e-01)
