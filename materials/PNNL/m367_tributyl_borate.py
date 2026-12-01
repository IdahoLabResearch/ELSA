# 367 - Tributyl Borate
# Formula and density from https://pubchem.ncbi.nlm.nih.gov/compound/Tributyl-borate

from elsa import EMaterial

m367 = EMaterial(name="Tributyl Borate", color=(147, 79, 5))
m367.set_density("g/cm3", 0.856700)
m367.add_nuclide("H1", 6.278348e-01)
m367.add_nuclide("H2", 7.220930e-05)
m367.add_nuclide("B10", 4.627907e-03)
m367.add_nuclide("B11", 1.862791e-02)
m367.add_nuclide("C12", 2.760837e-01)
m367.add_nuclide("C13", 2.986047e-03)
m367.add_nuclide("O16", 6.959791e-02)
m367.add_nuclide("O17", 2.651163e-05)
m367.add_nuclide("O18", 1.430233e-04)
