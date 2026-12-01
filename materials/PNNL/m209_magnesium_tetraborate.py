# 209 - Magnesium Tetraborate
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=195.
# Formula from www.chemicalregister.com/Magnesium_tetraborate/Suppliers/pid32346.htm#.
# Also called Magnesium Borate.

from elsa import EMaterial

m209 = EMaterial(name="Magnesium Tetraborate", color=(11, 35, 77))
m209.set_density("g/cm3", 2.530000)
m209.add_nuclide("B10", 6.633333e-02)
m209.add_nuclide("B11", 2.670000e-01)
m209.add_nuclide("O16", 5.819158e-01)
m209.add_nuclide("O17", 2.216667e-04)
m209.add_nuclide("O18", 1.195833e-03)
m209.add_nuclide("Mg24", 6.582500e-02)
m209.add_nuclide("Mg25", 8.333333e-03)
m209.add_nuclide("Mg26", 9.175000e-03)
