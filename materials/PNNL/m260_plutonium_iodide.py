# 260 - Plutonium Iodide
# Density and formula from MatWeb Material Property Data hwww.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 ‘Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m260 = EMaterial(name="Plutonium Iodide", color=(128, 128, 19))
m260.set_density("g/cm3", 6.920000)
m260.add_nuclide("I127", 7.500000e-01)
m260.add_nuclide("Pu238", 1.255626e-04)
m260.add_nuclide("Pu239", 2.338173e-01)
m260.add_nuclide("Pu240", 1.494171e-02)
m260.add_nuclide("Pu241", 9.919692e-04)
m260.add_nuclide("Pu242", 1.234829e-04)
