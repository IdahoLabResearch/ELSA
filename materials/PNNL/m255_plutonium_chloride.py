# 255 - Plutonium Chloride
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m255 = EMaterial(name="Plutonium Chloride", color=(94, 94, 2))
m255.set_density("g/cm3", 5.710000)
m255.add_nuclide("Cl35", 5.682000e-01)
m255.add_nuclide("Cl37", 1.818000e-01)
m255.add_nuclide("Pu238", 1.255626e-04)
m255.add_nuclide("Pu239", 2.338173e-01)
m255.add_nuclide("Pu240", 1.494171e-02)
m255.add_nuclide("Pu241", 9.919692e-04)
m255.add_nuclide("Pu242", 1.234829e-04)
