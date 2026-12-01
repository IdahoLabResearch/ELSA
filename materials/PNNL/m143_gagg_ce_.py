# 143 - GAGG(CE)
# Density from doi:10.3390/cryst9090480 and formula from https://www.x-zlab.com/product/gagg-scintillation-crystal//

from elsa import EMaterial

m143 = EMaterial(name="GAGG(CE)", color=(49, 114, 12))
m143.set_density("g/cm3", 6.630000)
m143.add_nuclide("Gd152", 3.000000e-04)
m143.add_nuclide("Gd154", 3.270000e-03)
m143.add_nuclide("Gd155", 2.220000e-02)
m143.add_nuclide("Gd156", 3.070500e-02)
m143.add_nuclide("Gd157", 2.347500e-02)
m143.add_nuclide("Gd158", 3.726000e-02)
m143.add_nuclide("Gd160", 3.279000e-02)
m143.add_nuclide("Al27", 1.000000e-01)
m143.add_nuclide("Ga69", 9.016200e-02)
m143.add_nuclide("Ga71", 5.983800e-02)
m143.add_nuclide("O16", 5.985420e-01)
m143.add_nuclide("O17", 2.280000e-04)
m143.add_nuclide("O18", 1.230000e-03)
