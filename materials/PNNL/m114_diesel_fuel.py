# 114 - Diesel Fuel
# Wikipedia says 'The average chemical formula for common diesel fuel is C12H23, ranging from approx. C10H20 to C15H28.' and says the density is 0.85 kg/L.
# InChem.org lists a density range of 0.87-0.95 g/cm3.
# EngineeringToolBox.com lists densities of USA classes 1D, 2D and 4D diesel fuels as 875, 849 and 959 kg/m3.

from elsa import EMaterial

m114 = EMaterial(name="Diesel Fuel", color=(202, 189, 42))
m114.set_density("g/cm3", 0.849000)
m114.add_nuclide("H1", 6.570673e-01)
m114.add_nuclide("H2", 7.557143e-05)
m114.add_nuclide("C12", 3.391886e-01)
m114.add_nuclide("C13", 3.668571e-03)
