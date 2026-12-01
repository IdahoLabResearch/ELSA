# 233 - Nylon, Type 6/10
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=210.
# en.wikipedia.org/wiki/Nylon shows 'Nylon 6,10 (or 610)' as  NH−(CH2)6−NH−CO−(CH2)8−CO.

from elsa import EMaterial

m233 = EMaterial(name="Nylon, Type 6/10", color=(249, 235, 11))
m233.set_density("g/cm3", 1.140000)
m233.add_nuclide("H1", 5.999310e-01)
m233.add_nuclide("H2", 6.900000e-05)
m233.add_nuclide("C12", 3.165760e-01)
m233.add_nuclide("C13", 3.424000e-03)
m233.add_nuclide("N14", 3.985440e-02)
m233.add_nuclide("N15", 1.456000e-04)
m233.add_nuclide("O16", 3.990280e-02)
m233.add_nuclide("O17", 1.520000e-05)
m233.add_nuclide("O18", 8.200000e-05)
