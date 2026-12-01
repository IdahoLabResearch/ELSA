# 303 - Rubber, Silicon
#  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# MatWeb lists a density of 1.12 g/cm3 for liquid silicon rubber.

from elsa import EMaterial

m303 = EMaterial(name="Rubber, Silicon", color=(116, 76, 247))
m303.set_density("g/cm3", 1.018500)
m303.add_nuclide("H1", 5.969592e-01)
m303.add_nuclide("H2", 6.865821e-05)
m303.add_nuclide("C12", 1.972309e-01)
m303.add_nuclide("C13", 2.133196e-03)
m303.add_nuclide("O16", 1.039177e-01)
m303.add_nuclide("O17", 3.958490e-05)
m303.add_nuclide("O18", 2.135501e-04)
m303.add_nuclide("Si28", 9.170401e-02)
m303.add_nuclide("Si29", 4.658635e-03)
m303.add_nuclide("Si30", 3.074600e-03)
