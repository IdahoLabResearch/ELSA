# 372 - Uranium Dioxide
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=272
# Formula from NIH PubChempubchem.ncbi.nlm.nih.gov, also B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018)”. Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’

from elsa import EMaterial

m372 = EMaterial(name="Uranium Dioxide", color=(229, 27, 27))
m372.set_density("g/cm3", 10.960000)
m372.add_nuclide("O16", 6.650467e-01)
m372.add_nuclide("O17", 2.533333e-04)
m372.add_nuclide("O18", 1.366667e-03)
m372.add_nuclide("U234", 9.048959e-05)
m372.add_nuclide("U235", 1.012398e-02)
m372.add_nuclide("U236", 4.637271e-05)
m372.add_nuclide("U238", 3.230725e-01)
