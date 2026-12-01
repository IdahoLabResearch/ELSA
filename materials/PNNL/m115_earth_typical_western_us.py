# 115 - Earth, Typical Western U.S.
# Composition (63.5% SiO2, 15.2% Al2O3, and 21.3% H2O) and density from p.135 of LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.

from elsa import EMaterial

m115 = EMaterial(name="Earth, Typical Western U.S.", color=(182, 41, 130))
m115.set_density("g/cm3", 1.520000)
m115.add_nuclide("H1", 3.168069e-01)
m115.add_nuclide("H2", 3.643698e-05)
m115.add_nuclide("O16", 5.003684e-01)
m115.add_nuclide("O17", 1.906032e-04)
m115.add_nuclide("O18", 1.028254e-03)
m115.add_nuclide("Al27", 3.995169e-02)
m115.add_nuclide("Si28", 1.306041e-01)
m115.add_nuclide("Si29", 6.634790e-03)
m115.add_nuclide("Si30", 4.378820e-03)
