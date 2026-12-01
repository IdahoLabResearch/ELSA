# 180 - Kennertium
# Kennertium is a high density tungsten alloy for shielding.
# Data from page 137 of  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.

from elsa import EMaterial

m180 = EMaterial(name="Kennertium", color=(73, 19, 220))
m180.set_density("g/cm3", 16.800000)
m180.add_nuclide("Ni58", 1.300322e-01)
m180.add_nuclide("Ni60", 5.008789e-02)
m180.add_nuclide("Ni61", 2.177294e-03)
m180.add_nuclide("Ni62", 6.942358e-03)
m180.add_nuclide("Ni64", 1.767774e-03)
m180.add_nuclide("Cu63", 2.033257e-01)
m180.add_nuclide("Cu65", 9.071004e-02)
m180.add_nuclide("W180", 6.179481e-04)
m180.add_nuclide("W182", 1.364635e-01)
m180.add_nuclide("W183", 7.369031e-02)
m180.add_nuclide("W184", 1.577827e-01)
m180.add_nuclide("W186", 1.464022e-01)
