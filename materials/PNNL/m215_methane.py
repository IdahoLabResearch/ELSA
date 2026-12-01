# 215 - Methane
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=197.
# MatWeb Material Property Data www.matweb.com lists a density of 0.5547 g/cm3 for liquid.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 0.415-0.45 g/cm3 and 0.422 g/cm3 at very cold temperatures as well as 0.7168 g/liter at 0-4° C.

from elsa import EMaterial

m215 = EMaterial(name="Methane", color=(250, 108, 179))
m215.set_density("g/cm3", 0.000667)
m215.add_nuclide("H1", 7.999080e-01)
m215.add_nuclide("H2", 9.200000e-05)
m215.add_nuclide("C12", 1.978600e-01)
m215.add_nuclide("C13", 2.140000e-03)
