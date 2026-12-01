# 206 - Lutetium Yttrium OxyorthoSilicate (LYSO)
# 'Large Size LSO and LYSO Crystals for Future High Energy Physics Experiments' Jianaing Chen et. al., IEEE Transactions on Nuclear Science, Vol. 54. No. 3, June 2007.
# Data confirmed via wikipedia (https://en.wikipedia.org/wiki/Lutetium-yttrium_oxyorthosilicate)

from elsa import EMaterial

m206 = EMaterial(name="Lutetium Yttrium OxyorthoSilicate (LYSO)", color=(1, 251, 204))
m206.set_density("g/cm3", 7.300000)
m206.add_nuclide("O16", 4.987850e-01)
m206.add_nuclide("O17", 1.900000e-04)
m206.add_nuclide("O18", 1.025000e-03)
m206.add_nuclide("Si28", 9.222300e-02)
m206.add_nuclide("Si29", 4.685000e-03)
m206.add_nuclide("Si30", 3.092000e-03)
m206.add_nuclide("Y89", 2.000000e-01)
m206.add_nuclide("Lu175", 1.948020e-01)
m206.add_nuclide("Lu176", 5.198000e-03)
