# 332 - Steel, Stainless 304L
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S30403 - Type 304L.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=e2147b8f727343b0b0d51efe02a6127e

from elsa import EMaterial

m332 = EMaterial(name="Steel, Stainless 304L", color=(129, 129, 129))
m332.set_density("g/cm3", 8.000000)
m332.add_nuclide("C12", 1.351446e-03)
m332.add_nuclide("C13", 1.461687e-05)
m332.add_nuclide("Mn55", 1.990998e-02)
m332.add_nuclide("P31", 7.945709e-04)
m332.add_nuclide("S32", 4.860133e-04)
m332.add_nuclide("S33", 3.837351e-06)
m332.add_nuclide("S34", 2.174499e-05)
m332.add_nuclide("S36", 5.116468e-08)
m332.add_nuclide("Si28", 1.795887e-02)
m332.add_nuclide("Si29", 9.123244e-04)
m332.add_nuclide("Si30", 6.021146e-04)
m332.add_nuclide("Cr50", 8.683339e-03)
m332.add_nuclide("Cr52", 1.674495e-01)
m332.add_nuclide("Cr53", 1.898743e-02)
m332.add_nuclide("Cr54", 4.726374e-03)
m332.add_nuclide("Ni58", 6.343446e-02)
m332.add_nuclide("Ni60", 2.443471e-02)
m332.add_nuclide("Ni61", 1.062164e-03)
m332.add_nuclide("Ni62", 3.386737e-03)
m332.add_nuclide("Ni64", 8.623852e-04)
m332.add_nuclide("Fe54", 3.886442e-02)
m332.add_nuclide("Fe56", 6.100882e-01)
m332.add_nuclide("Fe57", 1.408960e-02)
m332.add_nuclide("Fe58", 1.875067e-03)
