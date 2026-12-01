# 131 - Felt
# Density and weight fractions from page II.F.1-3 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).

from elsa import EMaterial

m131 = EMaterial(name="Felt", color=(167, 94, 117))
m131.set_density("g/cm3", 0.185000)
m131.add_nuclide("H1", 3.839994e-01)
m131.add_nuclide("H2", 4.416501e-05)
m131.add_nuclide("C12", 3.135169e-01)
m131.add_nuclide("C13", 3.390914e-03)
m131.add_nuclide("N14", 1.099584e-01)
m131.add_nuclide("N15", 4.017107e-04)
m131.add_nuclide("O16", 1.882300e-01)
m131.add_nuclide("O17", 7.170165e-05)
m131.add_nuclide("O18", 3.868115e-04)
