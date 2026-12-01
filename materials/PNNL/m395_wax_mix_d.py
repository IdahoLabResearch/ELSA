# 395 - Wax, Mix D
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=199.

from elsa import EMaterial

m395 = EMaterial(name="Wax, Mix D", color=(139, 172, 131))
m395.set_density("g/cm3", 0.990000)
m395.add_nuclide("H1", 6.587946e-01)
m395.add_nuclide("H2", 7.577009e-05)
m395.add_nuclide("C12", 3.174943e-01)
m395.add_nuclide("C13", 3.433932e-03)
m395.add_nuclide("O16", 1.081860e-02)
m395.add_nuclide("O17", 4.121083e-06)
m395.add_nuclide("O18", 2.223216e-05)
m395.add_nuclide("Mg24", 6.214450e-03)
m395.add_nuclide("Mg25", 7.867388e-04)
m395.add_nuclide("Mg26", 8.661994e-04)
m395.add_nuclide("Ti46", 1.228494e-04)
m395.add_nuclide("Ti47", 1.107878e-04)
m395.add_nuclide("Ti48", 1.097753e-03)
m395.add_nuclide("Ti49", 8.055944e-05)
m395.add_nuclide("Ti50", 7.713455e-05)
