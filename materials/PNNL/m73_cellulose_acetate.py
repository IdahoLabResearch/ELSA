# 73 - Cellulose Acetate
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=136.

from elsa import EMaterial

m73 = EMaterial(name="Cellulose Acetate", color=(29, 62, 127))
m73.set_density("g/cm3", 1.420000)
m73.add_nuclide("H1", 4.761242e-01)
m73.add_nuclide("H2", 5.476059e-05)
m73.add_nuclide("C12", 2.826668e-01)
m73.add_nuclide("C13", 3.057247e-03)
m73.add_nuclide("O16", 2.375184e-01)
m73.add_nuclide("O17", 9.047686e-05)
m73.add_nuclide("O18", 4.880989e-04)
