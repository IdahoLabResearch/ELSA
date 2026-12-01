# 343 - Strontium Iodide - 2.5 atom% Europium doped
#  Formula is SrI2(Eu) but the formula isn't used in the calculation due to the Tl dopant
#  Material information from the 2014 disertation by Emmanuel Rowe - High Performance Doped Strontium Iodide Crystal Growth Using a Modified Bridgman Method, Virginia Commonwealth University
#  Dopant (aka Activator) added at 2.5 atom percent as this is the optimal amount found in the disertation.

from elsa import EMaterial

m343 = EMaterial(
    name="Strontium Iodide - 2.5 atom% Europium doped", color=(254, 173, 145)
)
m343.set_density("g/cm3", 4.590000)
m343.add_nuclide("Sr84", 1.850845e-03)
m343.add_nuclide("Sr86", 3.258809e-02)
m343.add_nuclide("Sr87", 2.313556e-02)
m343.add_nuclide("Sr88", 2.729335e-01)
m343.add_nuclide("I127", 6.610170e-01)
m343.add_nuclide("Eu151", 4.051898e-03)
m343.add_nuclide("Eu153", 4.423103e-03)
