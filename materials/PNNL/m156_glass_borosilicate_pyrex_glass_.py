# 156 - Glass, Borosilicate (Pyrex Glass)
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=169.

from elsa import EMaterial

m156 = EMaterial(name="Glass, Borosilicate (Pyrex Glass)", color=(223, 104, 94))
m156.set_density("g/cm3", 2.230000)
m156.add_nuclide("B10", 1.401621e-02)
m156.add_nuclide("B11", 5.641701e-02)
m156.add_nuclide("O16", 6.395442e-01)
m156.add_nuclide("O17", 2.436188e-04)
m156.add_nuclide("O18", 1.314259e-03)
m156.add_nuclide("Na23", 2.331124e-02)
m156.add_nuclide("Al27", 8.203988e-03)
m156.add_nuclide("Si28", 2.354773e-01)
m156.add_nuclide("Si29", 1.196243e-02)
m156.add_nuclide("Si30", 7.894949e-03)
m156.add_nuclide("K39", 1.505869e-03)
m156.add_nuclide("K40", 1.889237e-07)
m156.add_nuclide("K41", 1.086747e-04)
