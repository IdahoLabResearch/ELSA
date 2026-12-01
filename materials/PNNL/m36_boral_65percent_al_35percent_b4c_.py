# 36 - Boral (65% Al-35% B4C)
# Density and weight fractions from  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009. This data in LA-UR-09-00380 evidently came from page II.F.1-1 of ARH-600  (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).

from elsa import EMaterial

m36 = EMaterial(name="Boral (65% Al-35% B4C)", color=(243, 8, 243))
m36.set_density("g/cm3", 2.530000)
m36.add_nuclide("B10", 9.043532e-02)
m36.add_nuclide("B11", 3.640135e-01)
m36.add_nuclide("C12", 1.122736e-01)
m36.add_nuclide("C13", 1.214321e-03)
m36.add_nuclide("Al27", 4.320633e-01)
