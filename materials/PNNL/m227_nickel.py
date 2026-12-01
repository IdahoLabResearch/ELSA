# 227 - Nickel
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=028.
# MatWeb Material Property Data www.matweb.com lists density 8.88 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 8.9, 8.90, and 8.908 g/cm3 from different sources.

from elsa import EMaterial

m227 = EMaterial(name="Nickel", color=(190, 144, 230))
m227.set_density("g/cm3", 8.902000)
m227.add_nuclide("Ni58", 6.807700e-01)
m227.add_nuclide("Ni60", 2.622300e-01)
m227.add_nuclide("Ni61", 1.139900e-02)
m227.add_nuclide("Ni62", 3.634600e-02)
m227.add_nuclide("Ni64", 9.255000e-03)
