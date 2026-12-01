# 141 - Freon-13B1
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=164.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists bromotrifluoromethane with densities of 1.5 relative to water and 1.58 g/ml at 20°C.

from elsa import EMaterial

m141 = EMaterial(name="Freon-13B1", color=(221, 14, 139))
m141.set_density("g/cm3", 1.500000)
m141.add_nuclide("C12", 1.978600e-01)
m141.add_nuclide("C13", 2.140000e-03)
m141.add_nuclide("F19", 6.000000e-01)
m141.add_nuclide("Br79", 1.013800e-01)
m141.add_nuclide("Br81", 9.862000e-02)
