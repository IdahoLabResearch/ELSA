# 257 - Plutonium Fluoride (PuF3)
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials. Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m257 = EMaterial(name="Plutonium Fluoride (PuF3)", color=(111, 111, 10))
m257.set_density("g/cm3", 9.330000)
m257.add_nuclide("F19", 7.500000e-01)
m257.add_nuclide("Pu238", 1.255626e-04)
m257.add_nuclide("Pu239", 2.338173e-01)
m257.add_nuclide("Pu240", 1.494171e-02)
m257.add_nuclide("Pu241", 9.919692e-04)
m257.add_nuclide("Pu242", 1.234829e-04)
