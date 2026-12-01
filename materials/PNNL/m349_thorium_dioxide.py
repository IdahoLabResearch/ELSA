# 349 - Thorium Dioxide
# https://pubchem.ncbi.nlm.nih.gov/compound/Thorium-dioxide

from elsa import EMaterial

m349 = EMaterial(name="Thorium Dioxide", color=(255, 102, 0))
m349.set_density("g/cm3", 9.700000)
m349.add_nuclide("O16", 6.650467e-01)
m349.add_nuclide("O17", 2.533333e-04)
m349.add_nuclide("O18", 1.366667e-03)
m349.add_nuclide("Th232", 3.333333e-01)
