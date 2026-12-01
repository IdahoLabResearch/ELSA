# 42 - Boron Carbide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=121.
# Formula also from http://www.matweb.com/search/datasheet.aspx?MatGUID=45fd34d496fe48e3ab513bcbc4079430
# Also listed at  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.

from elsa import EMaterial

m42 = EMaterial(name="Boron Carbide", color=(255, 0, 255))
m42.set_density("g/cm3", 2.520000)
m42.add_nuclide("B10", 1.592000e-01)
m42.add_nuclide("B11", 6.408000e-01)
m42.add_nuclide("C12", 1.978600e-01)
m42.add_nuclide("C13", 2.140000e-03)
