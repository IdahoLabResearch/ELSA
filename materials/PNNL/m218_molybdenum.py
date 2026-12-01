# 218 - Molybdenum
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=042.
# MatWeb Material Property Data www.matweb.com lists density 10.22 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 10.2 and 10.28 g/cm3 from different sources.

from elsa import EMaterial

m218 = EMaterial(name="Molybdenum", color=(233, 202, 250))
m218.set_density("g/cm3", 10.220000)
m218.add_nuclide("Mo92", 1.453000e-01)
m218.add_nuclide("Mo94", 9.150000e-02)
m218.add_nuclide("Mo95", 1.584000e-01)
m218.add_nuclide("Mo96", 1.667000e-01)
m218.add_nuclide("Mo97", 9.600000e-02)
m218.add_nuclide("Mo98", 2.439000e-01)
m218.add_nuclide("Mo100", 9.820000e-02)
