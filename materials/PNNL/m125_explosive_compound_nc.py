# 125 - Explosive compound, NC
# Density = 1.49 g/cm3 and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=138.
# General reference: Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, p. 13, John Wiley & Sons, Inc., New York, 1993.

from elsa import EMaterial

m125 = EMaterial(name="Explosive compound, NC", color=(101, 53, 233))
m125.set_density("g/cm3", 1.490000)
m125.add_nuclide("H1", 3.007291e-01)
m125.add_nuclide("H2", 3.458782e-05)
m125.add_nuclide("C12", 2.318788e-01)
m125.add_nuclide("C13", 2.507938e-03)
m125.add_nuclide("N14", 8.951688e-02)
m125.add_nuclide("N15", 3.270318e-04)
m125.add_nuclide("O16", 3.740944e-01)
m125.add_nuclide("O17", 1.425021e-04)
m125.add_nuclide("O18", 7.687616e-04)
