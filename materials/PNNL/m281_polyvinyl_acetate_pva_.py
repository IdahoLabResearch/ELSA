# 281 - Polyvinyl Acetate (PVA)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=229.
# Wikipedia says PVA is best known as wood glue or school glue.

from elsa import EMaterial

m281 = EMaterial(name="Polyvinyl Acetate (PVA)", color=(177, 250, 170))
m281.set_density("g/cm3", 1.190000)
m281.add_nuclide("H1", 4.999425e-01)
m281.add_nuclide("H2", 5.750000e-05)
m281.add_nuclide("C12", 3.297667e-01)
m281.add_nuclide("C13", 3.566667e-03)
m281.add_nuclide("O16", 1.662617e-01)
m281.add_nuclide("O17", 6.333333e-05)
m281.add_nuclide("O18", 3.416667e-04)
