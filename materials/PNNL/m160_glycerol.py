# 160 - Glycerol
# Density = 1.2613 from physics.nist.gov/cgi-bin/Star/compos.pl?matno=174.
# MatWeb Material Property Data www.matweb.com lists 'Glycerin (HOCH2(CHOH)CH2O2CCH3; Glycerol)' with a density = 1.2613 g/cm3 at 20C.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists glycerol, CH2OH-CHOH-CH2OH, densities of 1.26, 1.261 and 1.2613 g/cc at different temperatures from different sources.
# Also called glycerin (en.wikipedia.org/wiki/Glycerin).
# Formula from p.3-268 of CRC Handbook of Chemistry and Physics, 89th ed (www.hbcpnetbase.com) and Table 51.120 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960).

from elsa import EMaterial

m160 = EMaterial(name="Glycerol", color=(130, 136, 57))
m160.set_density("g/cm3", 1.261300)
m160.add_nuclide("H1", 5.713629e-01)
m160.add_nuclide("H2", 6.571429e-05)
m160.add_nuclide("C12", 2.119929e-01)
m160.add_nuclide("C13", 2.292857e-03)
m160.add_nuclide("O16", 2.137650e-01)
m160.add_nuclide("O17", 8.142857e-05)
m160.add_nuclide("O18", 4.392857e-04)
