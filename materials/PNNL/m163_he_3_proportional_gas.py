# 163 - He-3 proportional gas
# This density is calculated for T = 20 C and P = 1 atmosphere using a Van der Waals equation of state.

from elsa import EMaterial

m163 = EMaterial(name="He-3 proportional gas", color=(75, 64, 52))
m163.set_density("g/cm3", 0.000125)
m163.add_nuclide("He3", 1.000000e00)
