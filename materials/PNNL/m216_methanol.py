# 216 - Methanol
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=198.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 3-326.
# Also called methyl alcohol (Table 51.120 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960).
# MatWeb Material Property Data www.matweb.com lists densities of 0.7913, 0.7914 and 0.791 – 0.793 g/cm3 for different manufacture’s methanol (methyl alcohol).
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 0.7866, 0.79, 0.792, and 0.8100 g/cm3 at different temperatures from different sources.

from elsa import EMaterial

m216 = EMaterial(name="Methanol", color=(174, 89, 151))
m216.set_density("g/cm3", 0.791400)
m216.add_nuclide("H1", 6.665900e-01)
m216.add_nuclide("H2", 7.666667e-05)
m216.add_nuclide("C12", 1.648833e-01)
m216.add_nuclide("C13", 1.783333e-03)
m216.add_nuclide("O16", 1.662617e-01)
m216.add_nuclide("O17", 6.333333e-05)
m216.add_nuclide("O18", 3.416667e-04)
