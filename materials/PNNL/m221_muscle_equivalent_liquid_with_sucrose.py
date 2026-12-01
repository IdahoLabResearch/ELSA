# 221 - Muscle Equivalent-Liquid, with sucrose
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=203.

from elsa import EMaterial

m221 = EMaterial(name="Muscle Equivalent-Liquid, with sucrose", color=(251, 128, 128))
m221.set_density("g/cm3", 1.110000)
m221.add_nuclide("H1", 6.191853e-01)
m221.add_nuclide("H2", 7.121450e-05)
m221.add_nuclide("C12", 8.176017e-02)
m221.add_nuclide("C13", 8.842958e-04)
m221.add_nuclide("N14", 1.602369e-02)
m221.add_nuclide("N15", 5.853933e-05)
m221.add_nuclide("O16", 2.813315e-01)
m221.add_nuclide("O17", 1.071664e-04)
m221.add_nuclide("O18", 5.781344e-04)
