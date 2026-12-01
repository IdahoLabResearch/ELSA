# 230 - Nylon, Dupont ELVAmide 8062
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=208.

from elsa import EMaterial

m230 = EMaterial(name="Nylon, Dupont ELVAmide 8062", color=(166, 241, 97))
m230.set_density("g/cm3", 1.080000)
m230.add_nuclide("H1", 5.932850e-01)
m230.add_nuclide("H2", 6.823563e-05)
m230.add_nuclide("C12", 3.086043e-01)
m230.add_nuclide("C13", 3.337781e-03)
m230.add_nuclide("N14", 4.091107e-02)
m230.add_nuclide("N15", 1.494603e-04)
m230.add_nuclide("O16", 5.351372e-02)
m230.add_nuclide("O17", 2.038475e-05)
m230.add_nuclide("O18", 1.099704e-04)
