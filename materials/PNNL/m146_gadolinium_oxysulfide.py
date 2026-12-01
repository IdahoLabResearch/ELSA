# 146 - Gadolinium Oxysulfide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=166.
# Formula from Table 1A of Ceramic Scintillators by C. Greskovich & S. Duclos, Annual Review of Material Science, 1997, 27:69-88.
# Acronyms from en.wikipedia.org/wiki/Gadolinium_oxysulfide.

from elsa import EMaterial

m146 = EMaterial(name="Gadolinium Oxysulfide", color=(136, 76, 2))
m146.set_density("g/cm3", 7.440000)
m146.add_nuclide("O16", 3.990280e-01)
m146.add_nuclide("O17", 1.520000e-04)
m146.add_nuclide("O18", 8.200000e-04)
m146.add_nuclide("S32", 1.899800e-01)
m146.add_nuclide("S33", 1.500000e-03)
m146.add_nuclide("S34", 8.500000e-03)
m146.add_nuclide("S36", 2.000000e-05)
m146.add_nuclide("Gd152", 8.000000e-04)
m146.add_nuclide("Gd154", 8.720000e-03)
m146.add_nuclide("Gd155", 5.920000e-02)
m146.add_nuclide("Gd156", 8.188000e-02)
m146.add_nuclide("Gd157", 6.260000e-02)
m146.add_nuclide("Gd158", 9.936000e-02)
m146.add_nuclide("Gd160", 8.744000e-02)
