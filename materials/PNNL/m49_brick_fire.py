# 49 - Brick, Fire
# Density and weight fractions from LA-UR-09-00380, Criticality Calculations with MCNP5: A Primer, Jan. 09,
# which were taken from ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf), page II.F1-2.

from elsa import EMaterial

m49 = EMaterial(name="Brick, Fire", color=(100, 43, 90))
m49.set_density("g/cm3", 2.100000)
m49.add_nuclide("O16", 6.347883e-01)
m49.add_nuclide("O17", 2.418072e-04)
m49.add_nuclide("O18", 1.304486e-03)
m49.add_nuclide("Mg24", 3.994401e-03)
m49.add_nuclide("Mg25", 5.056844e-04)
m49.add_nuclide("Mg26", 5.567585e-04)
m49.add_nuclide("Al27", 1.609541e-01)
m49.add_nuclide("Si28", 1.695111e-01)
m49.add_nuclide("Si29", 8.611297e-03)
m49.add_nuclide("Si30", 5.683272e-03)
m49.add_nuclide("Ca40", 3.468425e-03)
m49.add_nuclide("Ca42", 2.314884e-05)
m49.add_nuclide("Ca43", 4.830128e-06)
m49.add_nuclide("Ca44", 7.463442e-05)
m49.add_nuclide("Ca46", 1.431149e-07)
m49.add_nuclide("Ca48", 6.690622e-06)
m49.add_nuclide("Ti46", 4.236740e-04)
m49.add_nuclide("Ti47", 3.820769e-04)
m49.add_nuclide("Ti48", 3.785848e-03)
m49.add_nuclide("Ti49", 2.778275e-04)
m49.add_nuclide("Ti50", 2.660159e-04)
m49.add_nuclide("Fe54", 3.001657e-04)
m49.add_nuclide("Fe56", 4.711960e-03)
m49.add_nuclide("Fe57", 1.088197e-04)
m49.add_nuclide("Fe58", 1.448191e-05)
