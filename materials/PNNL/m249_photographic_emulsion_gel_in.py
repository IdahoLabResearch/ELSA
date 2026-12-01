# 249 - Photographic Emulsion, Gel in
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=168.

from elsa import EMaterial

m249 = EMaterial(name="Photographic Emulsion, Gel in", color=(254, 63, 89))
m249.set_density("g/cm3", 1.291400)
m249.add_nuclide("H1", 5.468796e-01)
m249.add_nuclide("H2", 6.289839e-05)
m249.add_nuclide("C12", 2.327350e-01)
m249.add_nuclide("C13", 2.517198e-03)
m249.add_nuclide("N14", 5.373769e-02)
m249.add_nuclide("N15", 1.963198e-04)
m249.add_nuclide("O16", 1.611746e-01)
m249.add_nuclide("O17", 6.139553e-05)
m249.add_nuclide("O18", 3.312127e-04)
m249.add_nuclide("S32", 2.188689e-03)
m249.add_nuclide("S33", 1.728094e-05)
m249.add_nuclide("S34", 9.792535e-05)
m249.add_nuclide("S36", 2.304126e-07)
