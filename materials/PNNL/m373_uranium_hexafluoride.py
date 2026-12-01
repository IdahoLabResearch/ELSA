# 373 - Uranium Hexafluoride
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov
# The phase diagram for UF6 is at http://en.wikipedia.org/wiki/Uranium_hexafluoride.  Uranium isotopics assumed for LEU:  Wt% U234/235/236/238 = 0.0267/3.0/0.0138/96.9595.
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’
# Density of 4.68 g/cm3 is listed for liquid HF6 at an elevated temp. on p.201 of LA-10860-MS, Criticality Dimensions of Systems Containing 235U, 239Pu, and 233U by Paxton and Pruvost, 1986 revision issued July 1987.
# Density = 5.09 g/cm3 for solid UF6 based on p.4-97 of CRC Handbook of Chemistry and Physics, 89th Ed. (www.hbcpnetbase.com/) and en.wikipedia.org/wiki/Uranium_hexafluoride.

from elsa import EMaterial

m373 = EMaterial(name="Uranium Hexafluoride", color=(240, 48, 48))
m373.set_density("g/cm3", 5.090000)
m373.add_nuclide("F19", 8.571429e-01)
m373.add_nuclide("U234", 3.878125e-05)
m373.add_nuclide("U235", 4.338850e-03)
m373.add_nuclide("U236", 1.987402e-05)
m373.add_nuclide("U238", 1.384596e-01)
