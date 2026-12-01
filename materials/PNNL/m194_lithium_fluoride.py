# 194 - Lithium Fluoride
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=185.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-72.
# MatWeb Material Property Data www.matweb.com lists densities of 2.60 and 2.64 g/cm3
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists density of 2.64 g/cm3.

from elsa import EMaterial

m194 = EMaterial(name="Lithium Fluoride", color=(15, 141, 252))
m194.set_density("g/cm3", 2.635000)
m194.add_nuclide("Li6", 3.795000e-02)
m194.add_nuclide("Li7", 4.620500e-01)
m194.add_nuclide("F19", 5.000000e-01)
