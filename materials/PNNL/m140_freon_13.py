# 140 - Freon-13
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=163.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists chlorotrifluoromethane with densities of 1.3 relative to water.

from elsa import EMaterial

m140 = EMaterial(name="Freon-13", color=(202, 23, 245))
m140.set_density("g/cm3", 0.950000)
m140.add_nuclide("C12", 1.978600e-01)
m140.add_nuclide("C13", 2.140000e-03)
m140.add_nuclide("F19", 6.000000e-01)
m140.add_nuclide("Cl35", 1.515200e-01)
m140.add_nuclide("Cl37", 4.848000e-02)
