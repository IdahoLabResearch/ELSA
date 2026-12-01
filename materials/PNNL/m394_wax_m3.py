# 394 - Wax, M3
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=191.

from elsa import EMaterial

m394 = EMaterial(name="Wax, M3", color=(154, 129, 178))
m394.set_density("g/cm3", 1.050000)
m394.add_nuclide("H1", 6.321219e-01)
m394.add_nuclide("H2", 7.270238e-05)
m394.add_nuclide("C12", 3.011174e-01)
m394.add_nuclide("C13", 3.256804e-03)
m394.add_nuclide("O16", 3.203882e-02)
m394.add_nuclide("O17", 1.220441e-05)
m394.add_nuclide("O18", 6.583956e-05)
m394.add_nuclide("Mg24", 2.441842e-02)
m394.add_nuclide("Mg25", 3.091331e-03)
m394.add_nuclide("Mg26", 3.403555e-03)
m394.add_nuclide("Ca40", 3.887157e-04)
m394.add_nuclide("Ca42", 2.594352e-06)
m394.add_nuclide("Ca43", 5.413253e-07)
m394.add_nuclide("Ca44", 8.364478e-06)
m394.add_nuclide("Ca46", 1.603927e-08)
m394.add_nuclide("Ca48", 7.498358e-07)
