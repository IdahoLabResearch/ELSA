# 229 - Nitrogen
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=007.
# MatWeb Material Property Data www.matweb.com lists density of 0.001145 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 1.251 g/L.

from elsa import EMaterial

m229 = EMaterial(name="Nitrogen", color=(22, 144, 33))
m229.set_density("g/cm3", 0.001165)
m229.add_nuclide("N14", 9.963600e-01)
m229.add_nuclide("N15", 3.640000e-03)
