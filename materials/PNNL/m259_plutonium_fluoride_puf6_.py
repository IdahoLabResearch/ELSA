# 259 - Plutonium Fluoride (PuF6)
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m259 = EMaterial(name="Plutonium Fluoride (PuF6)", color=(136, 136, 23))
m259.set_density("g/cm3", 5.080000)
m259.add_nuclide("F19", 8.571429e-01)
m259.add_nuclide("Pu238", 7.175005e-05)
m259.add_nuclide("Pu239", 1.336099e-01)
m259.add_nuclide("Pu240", 8.538120e-03)
m259.add_nuclide("Pu241", 5.668395e-04)
m259.add_nuclide("Pu242", 7.056167e-05)
