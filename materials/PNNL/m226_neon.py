# 226 - Neon
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=010.
# MatWeb Material Property Data www.matweb.com lists density 0.000825 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 0.825 g/L.

from elsa import EMaterial

m226 = EMaterial(name="Neon", color=(197, 148, 205))
m226.set_density("g/cm3", 0.000839)
m226.add_nuclide("Ne20", 9.048000e-01)
m226.add_nuclide("Ne21", 2.700000e-03)
m226.add_nuclide("Ne22", 9.250000e-02)
