# 408 - Zirconium Hydride (Zr5H8)
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834. Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.4. ‘Compounds.’

from elsa import EMaterial

m408 = EMaterial(name="Zirconium Hydride (Zr5H8)", color=(199, 199, 199))
m408.set_density("g/cm3", 5.610000)
m408.add_nuclide("H1", 6.153138e-01)
m408.add_nuclide("H2", 7.076923e-05)
m408.add_nuclide("Zr90", 1.978846e-01)
m408.add_nuclide("Zr91", 4.315385e-02)
m408.add_nuclide("Zr92", 6.596154e-02)
m408.add_nuclide("Zr94", 6.684615e-02)
m408.add_nuclide("Zr96", 1.076923e-02)
