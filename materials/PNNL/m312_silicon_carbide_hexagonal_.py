# 312 - Silicon Carbide (hexagonal)
# Density and formula from CRC Materials Science and Engineer Handbook, 3rd Edition, by J.F. Shackelford and W. Alexander, CRC Press, 2001.
# CRC 100th edition (Internet Version 2019) says density of silicon carbide (hexagonal), also known as moissanite, is 3.16 g/cm3.
# NIH PubChem lists silicon carbide, carborundum, with densities of 3.2 and 3.23 g/cm3.

from elsa import EMaterial

m312 = EMaterial(name="Silicon Carbide (hexagonal)", color=(117, 65, 77))
m312.set_density("g/cm3", 3.210000)
m312.add_nuclide("C12", 4.946500e-01)
m312.add_nuclide("C13", 5.350000e-03)
m312.add_nuclide("Si28", 4.611150e-01)
m312.add_nuclide("Si29", 2.342500e-02)
m312.add_nuclide("Si30", 1.546000e-02)
