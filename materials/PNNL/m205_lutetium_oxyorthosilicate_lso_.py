# 205 - Lutetium Oxyorthosilicate (LSO)
# Density from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# Formula and density in Guohoa Ren, et al., Scintillation Characteristics of Luterium Oxyorthosilicate (Lu2SiO5:Ce) Crystals Doped with Cerium Ions at www.sciencedirect.com,
# 'Large Size LSO and LYSO Crystals for Future High Energy Physics Experiments' Jianaing Chen et. al., IEEE Transactions on Nuclear Science, Vol. 54. No. 3, June 2007.

from elsa import EMaterial

m205 = EMaterial(name="Lutetium Oxyorthosilicate (LSO)", color=(86, 68, 3))
m205.set_density("g/cm3", 7.400000)
m205.add_nuclide("O16", 6.234812e-01)
m205.add_nuclide("O17", 2.375000e-04)
m205.add_nuclide("O18", 1.281250e-03)
m205.add_nuclide("Si28", 1.152787e-01)
m205.add_nuclide("Si29", 5.856250e-03)
m205.add_nuclide("Si30", 3.865000e-03)
m205.add_nuclide("Lu175", 2.435025e-01)
m205.add_nuclide("Lu176", 6.497500e-03)
