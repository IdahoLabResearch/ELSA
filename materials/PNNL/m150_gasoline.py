# 150 - Gasoline
# Formula based on average of C8H18 per Table 51.101, Reactor Handbook 2nd ed, Vol.1, 1960.
# Density = 0.721 g/cm3 from Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers E. A. Avallone, editor, 1996.
# Density = 0.737 g/cm3 at www.simetric.co.uk/si_liquids.htm and www.engineeringtoolbox.com/liquids-densities-d_743.html.
# Density = 0.70 to 0.77 g/cm3 in Table 7.4 of Handbook of Petroleum Product Analysis by James G. Speight, 2002, John Wiley & Sons.
# Density = 0.70 to 0.74 in Table 51.102 of Reactor Handbook, 2nd edition, Vol. 1, Materials, C.R. Tipton, 1960.
# Weight fractions from Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, Avallone 1996.

from elsa import EMaterial

m150 = EMaterial(name="Gasoline", color=(216, 228, 27))
m150.set_density("g/cm3", 0.721000)
m150.add_nuclide("H1", 6.922281e-01)
m150.add_nuclide("H2", 7.961538e-05)
m150.add_nuclide("C12", 3.044000e-01)
m150.add_nuclide("C13", 3.292308e-03)
