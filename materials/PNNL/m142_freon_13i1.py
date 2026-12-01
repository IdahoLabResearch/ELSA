# 142 - Freon-13I1
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=165.
# NIH PubChem pubchem.ncbi.nlm.nih.gov calls this trifluoroiodomethane.

from elsa import EMaterial

m142 = EMaterial(name="Freon-13I1", color=(14, 47, 67))
m142.set_density("g/cm3", 1.800000)
m142.add_nuclide("C12", 1.978600e-01)
m142.add_nuclide("C13", 2.140000e-03)
m142.add_nuclide("F19", 6.000000e-01)
m142.add_nuclide("I127", 2.000000e-01)
