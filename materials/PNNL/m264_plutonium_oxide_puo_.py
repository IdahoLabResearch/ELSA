# 264 - Plutonium Oxide (PuO)
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m264 = EMaterial(name="Plutonium Oxide (PuO)", color=(123, 123, 16))
m264.set_density("g/cm3", 14.000000)
m264.add_nuclide("O16", 4.987850e-01)
m264.add_nuclide("O17", 1.900000e-04)
m264.add_nuclide("O18", 1.025000e-03)
m264.add_nuclide("Pu238", 2.511252e-04)
m264.add_nuclide("Pu239", 4.676346e-01)
m264.add_nuclide("Pu240", 2.988342e-02)
m264.add_nuclide("Pu241", 1.983938e-03)
m264.add_nuclide("Pu242", 2.469658e-04)
