# 272 - Polycarbonate
# Also called Makrolon or Lexan (en.wikipedia.org/wiki/Polycarbonate).
# Formula and density from www.polymerprocessing.com/polymers/PC.html
# Density and weight fractions match physics.nist.gov/cgi-bin/Star/compos.pl?matno=219.
# MatWeb www.matweb.com gives a density range for Acrylic/Polycarbonate Alloy of 1.12-1.29 g/cm3 and for Polycarbonate, Optical Grade 1.20-1.40 g/cm3

from elsa import EMaterial

m272 = EMaterial(name="Polycarbonate", color=(171, 63, 107))
m272.set_density("g/cm3", 1.200000)
m272.add_nuclide("H1", 4.241936e-01)
m272.add_nuclide("H2", 4.878788e-05)
m272.add_nuclide("C12", 4.796606e-01)
m272.add_nuclide("C13", 5.187879e-03)
m272.add_nuclide("O16", 9.068818e-02)
m272.add_nuclide("O17", 3.454545e-05)
m272.add_nuclide("O18", 1.863636e-04)
