# 385 - Uranium, Natural (NU)
# The Health Physics and Radiological Health Handbook, p. 286, B. Shleien, editor, Scinta, Inc., 1992.
# Density for natural uranium = 18.95 g/cm3, http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=092.

from elsa import EMaterial

m385 = EMaterial(name="Uranium, Natural (NU)", color=(250, 69, 69))
m385.set_density("g/cm3", 18.950000)
m385.add_nuclide("U234", 5.797118e-05)
m385.add_nuclide("U235", 7.295480e-03)
m385.add_nuclide("U238", 9.926465e-01)
