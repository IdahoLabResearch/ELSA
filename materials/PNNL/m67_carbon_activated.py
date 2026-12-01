# 67 - Carbon, Activated
# Average Density = 0.45 from https://en.wikipedia.org/wiki/Activated_carbon
# impurities are listed at https://www.researchgate.net/figure/Chemical-composition-of-activated-carbon_tbl1_318912346
# The presence of boron to represent impurities is discussed below under Carbon, Graphite.

from elsa import EMaterial

m67 = EMaterial(name="Carbon, Activated", color=(30, 30, 30))
m67.set_density("g/cm3", 0.450000)
m67.add_nuclide("B10", 2.210301e-07)
m67.add_nuclide("B11", 8.896740e-07)
m67.add_nuclide("C12", 9.892989e-01)
m67.add_nuclide("C13", 1.069999e-02)
