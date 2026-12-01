# 48 - Brick, Common Silica
# Density and weight fractions from LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# Also found density and weight fractions from ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf), page II.F1-2.  Density = 1.6 to 2.0 g/cm3 for medium brick in Table 6.1.5 of
# Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone  and T. Baumeister III, 10th edition.

from elsa import EMaterial

m48 = EMaterial(name="Brick, Common Silica", color=(159, 103, 193))
m48.set_density("g/cm3", 1.800000)
m48.add_nuclide("O16", 6.618157e-01)
m48.add_nuclide("O17", 2.521026e-04)
m48.add_nuclide("O18", 1.360027e-03)
m48.add_nuclide("Al27", 3.746635e-03)
m48.add_nuclide("Si28", 2.980913e-01)
m48.add_nuclide("Si29", 1.514327e-02)
m48.add_nuclide("Si30", 9.994233e-03)
m48.add_nuclide("Ca40", 6.846483e-03)
m48.add_nuclide("Ca42", 4.569454e-05)
m48.add_nuclide("Ca43", 9.534410e-06)
m48.add_nuclide("Ca44", 1.473243e-04)
m48.add_nuclide("Ca46", 2.825010e-07)
m48.add_nuclide("Ca48", 1.320692e-05)
m48.add_nuclide("Fe54", 1.481277e-04)
m48.add_nuclide("Fe56", 2.325288e-03)
m48.add_nuclide("Fe57", 5.370105e-05)
m48.add_nuclide("Fe58", 7.146624e-06)
