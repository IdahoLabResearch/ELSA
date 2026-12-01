# 68 - Carbon, Amorphous
# Density = 2.0 g/cm3 from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=006.
# The presence of boron to represent impurities is discussed below under Carbon, Graphite.  (Note, NIST lists just Carbon).

from elsa import EMaterial

m68 = EMaterial(name="Carbon, Amorphous", color=(40, 40, 40))
m68.set_density("g/cm3", 2.000000)
m68.add_nuclide("B10", 2.210301e-07)
m68.add_nuclide("B11", 8.896740e-07)
m68.add_nuclide("C12", 9.892989e-01)
m68.add_nuclide("C13", 1.069999e-02)
