# 261 - Plutonium Nitrate
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, Standard Composition Library, Table 7.2.4. Compounds.
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m261 = EMaterial(name="Plutonium Nitrate", color=(161, 161, 35))
m261.set_density("g/cm3", 2.447000)
m261.add_nuclide("N14", 2.344376e-01)
m261.add_nuclide("N15", 8.564706e-04)
m261.add_nuclide("O16", 7.041671e-01)
m261.add_nuclide("O17", 2.682353e-04)
m261.add_nuclide("O18", 1.447059e-03)
m261.add_nuclide("Pu238", 2.954414e-05)
m261.add_nuclide("Pu239", 5.501583e-02)
m261.add_nuclide("Pu240", 3.515696e-03)
m261.add_nuclide("Pu241", 2.334045e-04)
m261.add_nuclide("Pu242", 2.905480e-05)
