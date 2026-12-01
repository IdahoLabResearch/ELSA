# 52 - C-552 Air-Equivalent Plastic
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=126.

from elsa import EMaterial

m52 = EMaterial(name="C-552 Air-Equivalent Plastic", color=(110, 200, 117))
m52.set_density("g/cm3", 1.760000)
m52.add_nuclide("H1", 2.685604e-01)
m52.add_nuclide("H2", 3.088800e-05)
m52.add_nuclide("C12", 4.532377e-01)
m52.add_nuclide("C13", 4.902095e-03)
m52.add_nuclide("O16", 3.096326e-03)
m52.add_nuclide("O17", 1.179470e-06)
m52.add_nuclide("O18", 6.362930e-06)
m52.add_nuclide("F19", 2.686133e-01)
m52.add_nuclide("Si28", 1.431133e-03)
m52.add_nuclide("Si29", 7.270265e-05)
m52.add_nuclide("Si30", 4.798220e-05)
