# 399 - Yttrium Aluminum Oxide - 1 atom% Cerium
#  Formula is Y3Al5O12(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Material properties taken from https://www.epic-crystal.com/oxide-scintillators/yag-ce-scintillator.html
#  Dopant (aka Activator) added at 1 atom percent

from elsa import EMaterial

m399 = EMaterial(name="Yttrium Aluminum Oxide - 1 atom% Cerium", color=(75, 123, 33))
m399.set_density("g/cm3", 4.560000)
m399.add_nuclide("O16", 3.990280e-01)
m399.add_nuclide("O17", 1.520000e-04)
m399.add_nuclide("O18", 8.200000e-04)
m399.add_nuclide("Al27", 5.000000e-01)
m399.add_nuclide("Y89", 1.000000e-01)
