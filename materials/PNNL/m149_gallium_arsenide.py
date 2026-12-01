# 149 - Gallium Arsenide
# Density from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html
# MatWeb Material Property Data www.matweb.com has density of 5.316 g/cc.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 5.31 and 5.3176 g/cm3 from different sources.

from elsa import EMaterial

m149 = EMaterial(name="Gallium Arsenide", color=(84, 26, 238))
m149.set_density("g/cm3", 5.310000)
m149.add_nuclide("Ga69", 3.005400e-01)
m149.add_nuclide("Ga71", 1.994600e-01)
m149.add_nuclide("As75", 5.000000e-01)
