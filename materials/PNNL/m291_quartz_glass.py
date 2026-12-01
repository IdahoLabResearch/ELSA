# 291 - Quartz Glass
# Quartz glass is made from melting SiO2 (quartz) minerals into an amorphous (non-crystalline) form of SiO2.
# HeliosQuartz.com lists densities of 2.2, 2.21, and 2.15 g/cm3 for its glass products.
# MetaGlas.de lists a density of 2.2 g/cm^3.

from elsa import EMaterial

m291 = EMaterial(name="Quartz Glass", color=(169, 35, 95))
m291.set_density("g/cm3", 2.200000)
m291.add_nuclide("O16", 6.650467e-01)
m291.add_nuclide("O17", 2.533333e-04)
m291.add_nuclide("O18", 1.366667e-03)
m291.add_nuclide("Si28", 3.074100e-01)
m291.add_nuclide("Si29", 1.561667e-02)
m291.add_nuclide("Si30", 1.030667e-02)
