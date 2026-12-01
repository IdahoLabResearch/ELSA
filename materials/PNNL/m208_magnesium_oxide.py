# 208 - Magnesium Oxide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=194.
# MatWeb Material Property Data www.matweb.com lists density of 3.58 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 3.58 and 3.6 g/cm3.

from elsa import EMaterial

m208 = EMaterial(name="Magnesium Oxide", color=(9, 163, 214))
m208.set_density("g/cm3", 3.580000)
m208.add_nuclide("O16", 4.987850e-01)
m208.add_nuclide("O17", 1.900000e-04)
m208.add_nuclide("O18", 1.025000e-03)
m208.add_nuclide("Mg24", 3.949500e-01)
m208.add_nuclide("Mg25", 5.000000e-02)
m208.add_nuclide("Mg26", 5.505000e-02)
