# 203 - Lutetium Iodide(Cerium)
# Density and formula from https://www.americanelements.com/lutetium-iodide-13813-45-1

from elsa import EMaterial

m203 = EMaterial(name="Lutetium Iodide(Cerium)", color=(199, 92, 89))
m203.set_density("g/cm3", 5.600000)
m203.add_nuclide("Lu175", 2.435025e-01)
m203.add_nuclide("Lu176", 6.497500e-03)
m203.add_nuclide("I127", 7.500000e-01)
