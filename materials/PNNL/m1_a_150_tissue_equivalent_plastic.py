# 1 - A-150 Tissue-Equivalent Plastic
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=099.

from elsa import EMaterial

m1 = EMaterial(name="A-150 Tissue-Equivalent Plastic", color=(133, 56, 39))
m1.set_density("g/cm3", 1.127000)
m1.add_nuclide("H1", 5.835624e-01)
m1.add_nuclide("H2", 6.711739e-05)
m1.add_nuclide("C12", 3.708578e-01)
m1.add_nuclide("C13", 4.011098e-03)
m1.add_nuclide("N14", 1.447812e-02)
m1.add_nuclide("N15", 5.289289e-05)
m1.add_nuclide("O16", 1.893808e-02)
m1.add_nuclide("O17", 7.214002e-06)
m1.add_nuclide("O18", 3.891764e-05)
m1.add_nuclide("F19", 5.324057e-03)
m1.add_nuclide("Ca40", 2.580843e-03)
m1.add_nuclide("Ca42", 1.722496e-05)
m1.add_nuclide("Ca43", 3.594080e-06)
m1.add_nuclide("Ca44", 5.553520e-05)
m1.add_nuclide("Ca46", 1.064913e-07)
m1.add_nuclide("Ca48", 4.978467e-06)
