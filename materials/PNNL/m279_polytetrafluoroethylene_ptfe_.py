# 279 - Polytetrafluoroethylene (PTFE)
# Density = 2.25 g/cm3 at physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html.
# Density = 2.20 g/cm3 at physics.nist.gov/cgi-bin/Star/compos.pl?matno=227.
# Also called Teflon (en.wikipedia.org/wiki/Teflon).
# MatWeb.com lists densities of 0.700-3.35 g/cm3 for molded polytetrafluoroethylene.

from elsa import EMaterial

m279 = EMaterial(name="Polytetrafluoroethylene (PTFE)", color=(62, 77, 154))
m279.set_density("g/cm3", 2.250000)
m279.add_nuclide("C12", 3.297667e-01)
m279.add_nuclide("C13", 3.566667e-03)
m279.add_nuclide("F19", 6.666667e-01)
