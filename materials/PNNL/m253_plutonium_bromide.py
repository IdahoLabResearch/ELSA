# 253 - Plutonium Bromide
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m253 = EMaterial(name="Plutonium Bromide", color=(144, 144, 27))
m253.set_density("g/cm3", 6.750000)
m253.add_nuclide("Br79", 3.801750e-01)
m253.add_nuclide("Br81", 3.698250e-01)
m253.add_nuclide("Pu238", 1.255626e-04)
m253.add_nuclide("Pu239", 2.338173e-01)
m253.add_nuclide("Pu240", 1.494171e-02)
m253.add_nuclide("Pu241", 9.919692e-04)
m253.add_nuclide("Pu242", 1.234829e-04)
