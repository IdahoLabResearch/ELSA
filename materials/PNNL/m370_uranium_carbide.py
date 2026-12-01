# 370 - Uranium Carbide
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=271
# Formula from NIH PubChem pubchem.ncbi.nlm.nih.gov
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’
# Density same as physics.nist.gov/cgi-bin/Star/compos.pl?matno=271.

from elsa import EMaterial

m370 = EMaterial(name="Uranium Carbide", color=(231, 31, 31))
m370.set_density("g/cm3", 13.630000)
m370.add_nuclide("C12", 4.946500e-01)
m370.add_nuclide("C13", 5.350000e-03)
m370.add_nuclide("U234", 1.357344e-04)
m370.add_nuclide("U235", 1.518598e-02)
m370.add_nuclide("U236", 6.955906e-05)
m370.add_nuclide("U238", 4.846087e-01)
