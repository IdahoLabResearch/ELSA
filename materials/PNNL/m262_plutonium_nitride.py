# 262 - Plutonium Nitride
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, Standard Composition Library, Table 7.2.4. Compounds.
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m262 = EMaterial(name="Plutonium Nitride", color=(106, 106, 8))
m262.set_density("g/cm3", 14.250000)
m262.add_nuclide("N14", 4.981800e-01)
m262.add_nuclide("N15", 1.820000e-03)
m262.add_nuclide("Pu238", 2.511252e-04)
m262.add_nuclide("Pu239", 4.676346e-01)
m262.add_nuclide("Pu240", 2.988342e-02)
m262.add_nuclide("Pu241", 1.983938e-03)
m262.add_nuclide("Pu242", 2.469658e-04)
