# 139 - Freon-12B2
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=162.
# NIH PubChem lists pubchem.ncbi.nlm.nih.gov difluorodibromomethane with densities of 2.29 and 2.3063 g/cm3 at 59°F and 15°F.
# NIH PubChem lists pubchem.ncbi.nlm.nih.gov difluorodibromomethane lists a density for gas as 8.7 kg/m3.

from elsa import EMaterial

m139 = EMaterial(name="Freon-12B2", color=(94, 32, 253))
m139.set_density("g/cm3", 1.800000)
m139.add_nuclide("C12", 1.978600e-01)
m139.add_nuclide("C13", 2.140000e-03)
m139.add_nuclide("F19", 4.000000e-01)
m139.add_nuclide("Br79", 2.027600e-01)
m139.add_nuclide("Br81", 1.972400e-01)
