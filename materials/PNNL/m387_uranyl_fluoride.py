# 387 - Uranyl Fluoride
# Formula from NIH PubChempubchem.ncbi.nlm.nih.gov
# Density from Dean, J.A. (ed.). Lange's Handbook of Chemistry. 13 ed.
# New York, NY: McGraw-Hill Book Co., 1985., p. 4-126, B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’
# Also LA-10860-MS, Criticality Dimensions of Systems Containing 235U, 239Pu, and 233U by H. C. Paxton and N. L. Pruvost, 1986 revision issued July 1987, page 201.

from elsa import EMaterial

m387 = EMaterial(name="Uranyl Fluoride", color=(242, 52, 52))
m387.set_density("g/cm3", 6.370000)
m387.add_nuclide("O16", 3.990280e-01)
m387.add_nuclide("O17", 1.520000e-04)
m387.add_nuclide("O18", 8.200000e-04)
m387.add_nuclide("F19", 4.000000e-01)
m387.add_nuclide("U234", 5.429376e-05)
m387.add_nuclide("U235", 6.074390e-03)
m387.add_nuclide("U236", 2.782363e-05)
m387.add_nuclide("U238", 1.938435e-01)
