# 193 - Lithium Amide
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=183.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-71.
# MatWeb Material Property Data www.matweb.com lists density of 1.18 g/cm3
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists density of 1.18 g/cm3.

from elsa import EMaterial

m193 = EMaterial(name="Lithium Amide", color=(2, 114, 239))
m193.set_density("g/cm3", 1.178000)
m193.add_nuclide("H1", 4.999425e-01)
m193.add_nuclide("H2", 5.750000e-05)
m193.add_nuclide("Li6", 1.897500e-02)
m193.add_nuclide("Li7", 2.310250e-01)
m193.add_nuclide("N14", 2.490900e-01)
m193.add_nuclide("N15", 9.100000e-04)
