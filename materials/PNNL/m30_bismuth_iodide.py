# 30 - Bismuth Iodide
# MatWeb.com lists density of 5.778 g/cm3.

from elsa import EMaterial

m30 = EMaterial(name="Bismuth Iodide", color=(58, 249, 0))
m30.set_density("g/cm3", 5.778000)
m30.add_nuclide("I127", 7.500000e-01)
m30.add_nuclide("Bi209", 2.500000e-01)
