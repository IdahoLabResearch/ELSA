# 138 - Freon-12
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=161.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists dichlorodifluoromethane with densities of 1.35 and 1.486 g/cm3 at 59°F and -29.8°C.

from elsa import EMaterial

m138 = EMaterial(name="Freon-12", color=(111, 41, 191))
m138.set_density("g/cm3", 1.120000)
m138.add_nuclide("C12", 1.978600e-01)
m138.add_nuclide("C13", 2.140000e-03)
m138.add_nuclide("F19", 4.000000e-01)
m138.add_nuclide("Cl35", 3.030400e-01)
m138.add_nuclide("Cl37", 9.696000e-02)
