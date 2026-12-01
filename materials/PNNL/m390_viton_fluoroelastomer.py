# 390 - Viton Fluoroelastomer
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=275.

from elsa import EMaterial

m390 = EMaterial(name="Viton Fluoroelastomer", color=(16, 192, 223))
m390.set_density("g/cm3", 1.800000)
m390.add_nuclide("H1", 1.333070e-01)
m390.add_nuclide("H2", 1.533207e-05)
m390.add_nuclide("C12", 3.297778e-01)
m390.add_nuclide("C13", 3.566787e-03)
m390.add_nuclide("F19", 5.333331e-01)
