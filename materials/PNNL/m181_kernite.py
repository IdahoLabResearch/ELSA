# 181 - Kernite
# Density and formula from page II.F.1-4 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).
# Density 1.95 g/cm3 and formula also at MatWeb Material Property Data www.matweb.com.

from elsa import EMaterial

m181 = EMaterial(name="Kernite", color=(221, 253, 6))
m181.set_density("g/cm3", 1.950000)
m181.add_nuclide("H1", 3.199632e-01)
m181.add_nuclide("H2", 3.680000e-05)
m181.add_nuclide("B10", 3.184000e-02)
m181.add_nuclide("B11", 1.281600e-01)
m181.add_nuclide("O16", 4.389308e-01)
m181.add_nuclide("O17", 1.672000e-04)
m181.add_nuclide("O18", 9.020000e-04)
m181.add_nuclide("Na23", 8.000000e-02)
