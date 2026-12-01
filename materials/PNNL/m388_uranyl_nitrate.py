# 388 - Uranyl Nitrate
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov

from elsa import EMaterial

m388 = EMaterial(name="Uranyl Nitrate", color=(248, 65, 65))
m388.set_density("g/cm3", 2.810000)
m388.add_nuclide("N14", 1.811564e-01)
m388.add_nuclide("N15", 6.618182e-04)
m388.add_nuclide("O16", 7.255055e-01)
m388.add_nuclide("O17", 2.763636e-04)
m388.add_nuclide("O18", 1.490909e-03)
m388.add_nuclide("U234", 2.467898e-05)
m388.add_nuclide("U235", 2.761087e-03)
m388.add_nuclide("U236", 1.264710e-05)
m388.add_nuclide("U238", 8.811068e-02)
