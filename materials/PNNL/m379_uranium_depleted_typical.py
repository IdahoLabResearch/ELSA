# 379 - Uranium, Depleted, Typical
# The Health Physics and Radiological Health Handbook, p. 286, B. Shleien, editor, Scinta, Inc., 1992.
# Density adjusted from 18.95 g/cm3 to maintain same total atoms as for natural uranium based on http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m379 = EMaterial(name="Uranium, Depleted, Typical", color=(238, 44, 44))
m379.set_density("g/cm3", 18.951157)
m379.add_nuclide("U234", 5.085502e-06)
m379.add_nuclide("U235", 2.531901e-03)
m379.add_nuclide("U238", 9.974630e-01)
