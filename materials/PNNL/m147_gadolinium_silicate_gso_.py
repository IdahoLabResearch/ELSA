# 147 - Gadolinium Silicate (GSO)
# Density = 6.71 g/cm3 for GSO from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# Formula from M. Tanaka, et al., Applications of Cerium-Doped Gadolinium Silicate Gd2SiO5:Ce Scintillator to Calorimeters in High Radiation Environment at citeseerx.ist.psu.edu/viewdoc/summary?doi=10.1.1.30.4620.
# MatWeb Material Property Data www.matweb.com has same chemical formula and density, 6.71 g/cc.

from elsa import EMaterial

m147 = EMaterial(name="Gadolinium Silicate (GSO)", color=(140, 80, 0))
m147.set_density("g/cm3", 6.710000)
m147.add_nuclide("O16", 6.234812e-01)
m147.add_nuclide("O17", 2.375000e-04)
m147.add_nuclide("O18", 1.281250e-03)
m147.add_nuclide("Si28", 1.152787e-01)
m147.add_nuclide("Si29", 5.856250e-03)
m147.add_nuclide("Si30", 3.865000e-03)
m147.add_nuclide("Gd152", 5.000000e-04)
m147.add_nuclide("Gd154", 5.450000e-03)
m147.add_nuclide("Gd155", 3.700000e-02)
m147.add_nuclide("Gd156", 5.117500e-02)
m147.add_nuclide("Gd157", 3.912500e-02)
m147.add_nuclide("Gd158", 6.210000e-02)
m147.add_nuclide("Gd160", 5.465000e-02)
