# 409 - Zirconium Hydride (ZrH2)
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’

from elsa import EMaterial

m409 = EMaterial(name="Zirconium Hydride (ZrH2)", color=(204, 204, 204))
m409.set_density("g/cm3", 5.600000)
m409.add_nuclide("H1", 6.665900e-01)
m409.add_nuclide("H2", 7.666667e-05)
m409.add_nuclide("Zr90", 1.715000e-01)
m409.add_nuclide("Zr91", 3.740000e-02)
m409.add_nuclide("Zr92", 5.716667e-02)
m409.add_nuclide("Zr94", 5.793333e-02)
m409.add_nuclide("Zr96", 9.333333e-03)
