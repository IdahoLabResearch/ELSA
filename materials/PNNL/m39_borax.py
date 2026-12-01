# 39 - Borax
# Density and formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-91, for sodium tetraborate decahydrate.
# Also listed at LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# Criticality Handbook Volume 1 (ARH-600, 1968) per page II.F.1-1 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf)

from elsa import EMaterial

m39 = EMaterial(name="Borax", color=(247, 12, 247))
m39.set_density("g/cm3", 1.730000)
m39.add_nuclide("Na23", 4.651163e-02)
m39.add_nuclide("B10", 1.851163e-02)
m39.add_nuclide("B11", 7.451163e-02)
m39.add_nuclide("O16", 3.943881e-01)
m39.add_nuclide("O17", 1.502326e-04)
m39.add_nuclide("O18", 8.104651e-04)
m39.add_nuclide("H1", 4.650628e-01)
m39.add_nuclide("H2", 5.348837e-05)
