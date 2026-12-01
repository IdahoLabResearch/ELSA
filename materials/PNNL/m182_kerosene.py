# 182 - Kerosene
# Average composition (near C14H30 wt. fractions and density (0.819 g/cm3 at 16C) from Table 51.104 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Density also 0.819 g/cm3 in Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, 10th edition.
# Density = 0.817 g/cm3 at www.simetric.co.uk/siliquids.htm.
# Density = 0.820 at www.engineeringtoolbox.com/liquids-densities-d_743.html and 0.810 g/cm3 at physics.info/density.
# Density = 0.77 to 0.82 g/cm3 in Table 7.4 of Handbook of Petroleum Product Analysis by James G. Speight, 2002, John Wiley & Sons.
# Density = 0.775 to 0.840 g/cm3 for jet kerosene at MatWeb Material Property Data www.matweb.com.

from elsa import EMaterial

m182 = EMaterial(name="Kerosene", color=(209, 45, 108))
m182.set_density("g/cm3", 0.819000)
m182.add_nuclide("H1", 6.817396e-01)
m182.add_nuclide("H2", 7.840907e-05)
m182.add_nuclide("C12", 3.147775e-01)
m182.add_nuclide("C13", 3.404547e-03)
