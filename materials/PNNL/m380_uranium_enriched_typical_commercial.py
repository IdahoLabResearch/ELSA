# 380 - Uranium, Enriched, Typical Commercial
# The Health Physics and Radiological Health Handbook, p. 286, B. Shleien, editor, Scinta, Inc., 1992.
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m380 = EMaterial(name="Uranium, Enriched, Typical Commercial", color=(233, 35, 35))
m380.set_density("g/cm3", 18.944492)
m380.add_nuclide("U234", 3.101065e-04)
m380.add_nuclide("U235", 2.996716e-02)
m380.add_nuclide("U238", 9.697227e-01)
