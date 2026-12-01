# 263 - Plutonium Oxide (Pu2O3)
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials. Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m263 = EMaterial(name="Plutonium Oxide (Pu2O3)", color=(157, 157, 33))
m263.set_density("g/cm3", 10.500000)
m263.add_nuclide("O16", 5.985420e-01)
m263.add_nuclide("O17", 2.280000e-04)
m263.add_nuclide("O18", 1.230000e-03)
m263.add_nuclide("Pu238", 2.009002e-04)
m263.add_nuclide("Pu239", 3.741076e-01)
m263.add_nuclide("Pu240", 2.390674e-02)
m263.add_nuclide("Pu241", 1.587151e-03)
m263.add_nuclide("Pu242", 1.975727e-04)
