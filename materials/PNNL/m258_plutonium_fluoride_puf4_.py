# 258 - Plutonium Fluoride (PuF4)
# Density and formula from MatWeb Material Property Data www.matweb.com
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials. Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m258 = EMaterial(name="Plutonium Fluoride (PuF4)", color=(128, 128, 0))
m258.set_density("g/cm3", 7.100000)
m258.add_nuclide("F19", 8.000000e-01)
m258.add_nuclide("Pu238", 1.004501e-04)
m258.add_nuclide("Pu239", 1.870538e-01)
m258.add_nuclide("Pu240", 1.195337e-02)
m258.add_nuclide("Pu241", 7.935753e-04)
m258.add_nuclide("Pu242", 9.878634e-05)
