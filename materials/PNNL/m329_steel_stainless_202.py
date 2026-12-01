# 329 - Steel, Stainless 202
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S20200 - Type 202.
# Weight fractions for Mn, Cr and Ni are set at the average of the given range.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=d92b11c51d284edfbfea21ed274d55d5

from elsa import EMaterial

m329 = EMaterial(name="Steel, Stainless 202", color=(121, 121, 121))
m329.set_density("g/cm3", 7.860000)
m329.add_nuclide("C12", 6.660894e-03)
m329.add_nuclide("C13", 7.204242e-05)
m329.add_nuclide("Mn55", 8.586434e-02)
m329.add_nuclide("P31", 1.044324e-03)
m329.add_nuclide("S32", 4.790844e-04)
m329.add_nuclide("S33", 3.782643e-06)
m329.add_nuclide("S34", 2.143498e-05)
m329.add_nuclide("S36", 5.043524e-08)
m329.add_nuclide("Si28", 1.770283e-02)
m329.add_nuclide("Si29", 8.993177e-04)
m329.add_nuclide("Si30", 5.935305e-04)
m329.add_nuclide("Cr50", 8.109041e-03)
m329.add_nuclide("Cr52", 1.563748e-01)
m329.add_nuclide("Cr53", 1.773165e-02)
m329.add_nuclide("Cr54", 4.413782e-03)
m329.add_nuclide("Ni58", 3.126505e-02)
m329.add_nuclide("Ni60", 1.204318e-02)
m329.add_nuclide("Ni61", 5.235106e-04)
m329.add_nuclide("Ni62", 1.669227e-03)
m329.add_nuclide("Ni64", 4.250452e-04)
m329.add_nuclide("N14", 9.587241e-03)
m329.add_nuclide("N15", 3.502505e-05)
m329.add_nuclide("Fe54", 3.766991e-02)
m329.add_nuclide("Fe56", 5.913369e-01)
m329.add_nuclide("Fe57", 1.365655e-02)
m329.add_nuclide("Fe58", 1.817436e-03)
