# 109 - Concrete, Regulatory Concrete (developed for U.S. NRC)
# B. T. Rearden and M. A. Jessee, Eds., SCALE Code System, ORNL/TM-2005/39, Version 6.2.3, Oak Ridge National Laboratory, Oak Ridge, Tennessee (March 2018). Available from Radiation Safety Information Computational Center as CCC-834.  Data taken from Section 7.2, ‘Standard Composition Library,’ Table 7.2.5 ‘Alloys and mixtures.’
# Same data listed on page 135 of  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.

from elsa import EMaterial

m109 = EMaterial(
    name="Concrete, Regulatory Concrete (developed for U.S. NRC)", color=(16, 84, 16)
)
m109.set_density("g/cm3", 2.300000)
m109.add_nuclide("H1", 1.680130e-01)
m109.add_nuclide("H2", 1.932371e-05)
m109.add_nuclide("O16", 5.618156e-01)
m109.add_nuclide("O17", 2.140100e-04)
m109.add_nuclide("O18", 1.154527e-03)
m109.add_nuclide("Na23", 2.136515e-02)
m109.add_nuclide("Al27", 2.134296e-02)
m109.add_nuclide("Si28", 1.874292e-01)
m109.add_nuclide("Si29", 9.521547e-03)
m109.add_nuclide("Si30", 6.284018e-03)
m109.add_nuclide("Ca40", 1.802589e-02)
m109.add_nuclide("Ca42", 1.203077e-04)
m109.add_nuclide("Ca43", 2.510284e-05)
m109.add_nuclide("Ca44", 3.878854e-04)
m109.add_nuclide("Ca46", 7.437879e-07)
m109.add_nuclide("Ca48", 3.477208e-05)
m109.add_nuclide("Fe54", 2.481823e-04)
m109.add_nuclide("Fe56", 3.895931e-03)
m109.add_nuclide("Fe57", 8.997403e-05)
m109.add_nuclide("Fe58", 1.197389e-05)
