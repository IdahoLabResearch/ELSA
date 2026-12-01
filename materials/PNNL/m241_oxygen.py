# 241 - Oxygen
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=008.
# MatWeb Material Property Data www.matweb.com lists density of 0.001308 g/cm3.
# NIH PubChem pubchem.ncbi.nlm.nih.gov lists densities of 1.429 g/L at 0° C.

from elsa import EMaterial

m241 = EMaterial(name="Oxygen", color=(85, 81, 235))
m241.set_density("g/cm3", 0.001332)
m241.add_nuclide("O16", 9.975700e-01)
m241.add_nuclide("O17", 3.800000e-04)
m241.add_nuclide("O18", 2.050000e-03)
