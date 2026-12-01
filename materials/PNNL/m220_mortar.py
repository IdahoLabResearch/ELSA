# 220 - Mortar
#  Composition and density are from MatWeb at http://www.matweb.com/search/DataSheet.aspx?MatGUID=9bc4f6f6a2e9463cbf4633a9fa412c25 and
# https://www.sheffield-pottery.com/Blakbond-Mortar-for-IFB-Soft-Bricks-and-Hard-Brick-p/ncblackbond.htm
# Density of 2.162 g/cm3 is given at https://www.aqua-calc.com/page/density-table/substance/cement-coma-and-blank-mortar

from elsa import EMaterial

m220 = EMaterial(name="Mortar", color=(5, 245, 197))
m220.set_density("g/cm3", 1.970000)
m220.add_nuclide("Al27", 1.765730e-01)
m220.add_nuclide("Ca40", 1.083360e-03)
m220.add_nuclide("Ca42", 7.230523e-06)
m220.add_nuclide("Ca43", 1.508687e-06)
m220.add_nuclide("Ca44", 2.331201e-05)
m220.add_nuclide("Ca46", 4.470184e-08)
m220.add_nuclide("Ca48", 2.089811e-06)
m220.add_nuclide("O16", 6.235543e-01)
m220.add_nuclide("O17", 2.375278e-04)
m220.add_nuclide("O18", 1.281400e-03)
m220.add_nuclide("Fe54", 2.446420e-04)
m220.add_nuclide("Fe56", 3.840356e-03)
m220.add_nuclide("Fe57", 8.869058e-05)
m220.add_nuclide("Fe58", 1.180309e-05)
m220.add_nuclide("K39", 3.722005e-03)
m220.add_nuclide("K40", 4.669563e-07)
m220.add_nuclide("K41", 2.686076e-04)
m220.add_nuclide("Na23", 1.819700e-02)
m220.add_nuclide("Si28", 1.541984e-01)
m220.add_nuclide("Si29", 7.833399e-03)
m220.add_nuclide("Si30", 5.169876e-03)
m220.add_nuclide("Ti46", 3.020352e-04)
m220.add_nuclide("Ti47", 2.723808e-04)
m220.add_nuclide("Ti48", 2.698913e-03)
m220.add_nuclide("Ti49", 1.980619e-04)
m220.add_nuclide("Ti50", 1.896415e-04)
