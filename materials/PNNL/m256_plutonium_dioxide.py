# 256 - Plutonium Dioxide
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, Standard Composition Library, Table 7.2.4. Compounds.
# Plutonium isotopics for WGPu from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.

from elsa import EMaterial

m256 = EMaterial(name="Plutonium Dioxide", color=(115, 115, 12))
m256.set_density("g/cm3", 11.460000)
m256.add_nuclide("O16", 6.650467e-01)
m256.add_nuclide("O17", 2.533333e-04)
m256.add_nuclide("O18", 1.366667e-03)
m256.add_nuclide("Pu238", 1.674168e-04)
m256.add_nuclide("Pu239", 3.117564e-01)
m256.add_nuclide("Pu240", 1.992228e-02)
m256.add_nuclide("Pu241", 1.322626e-03)
m256.add_nuclide("Pu242", 1.646439e-04)
