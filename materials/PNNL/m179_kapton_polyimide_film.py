# 179 - Kapton Polyimide Film
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=179.

from elsa import EMaterial

m179 = EMaterial(name="Kapton Polyimide Film", color=(81, 208, 98))
m179.set_density("g/cm3", 1.420000)
m179.add_nuclide("H1", 2.563623e-01)
m179.add_nuclide("H2", 2.948506e-05)
m179.add_nuclide("C12", 5.580852e-01)
m179.add_nuclide("C13", 6.036098e-03)
m179.add_nuclide("N14", 5.109488e-02)
m179.add_nuclide("N15", 1.866648e-04)
m179.add_nuclide("O16", 1.278938e-01)
m179.add_nuclide("O17", 4.871804e-05)
m179.add_nuclide("O18", 2.628210e-04)
