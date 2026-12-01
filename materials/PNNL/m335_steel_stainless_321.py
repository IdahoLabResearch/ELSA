# 335 - Steel, Stainless 321
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S32100 - Type 321.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=5b0e95f294c04e2d87da228e8018e2ff

from elsa import EMaterial

m335 = EMaterial(name="Steel, Stainless 321", color=(70, 70, 70))
m335.set_density("g/cm3", 8.000000)
m335.add_nuclide("C12", 3.600887e-03)
m335.add_nuclide("C13", 3.894621e-05)
m335.add_nuclide("Mn55", 1.989358e-02)
m335.add_nuclide("P31", 7.939163e-04)
m335.add_nuclide("S32", 4.856129e-04)
m335.add_nuclide("S33", 3.834190e-06)
m335.add_nuclide("S34", 2.172707e-05)
m335.add_nuclide("S36", 5.112253e-08)
m335.add_nuclide("Si28", 1.794407e-02)
m335.add_nuclide("Si29", 9.115728e-04)
m335.add_nuclide("Si30", 6.016186e-04)
m335.add_nuclide("Cr50", 8.219543e-03)
m335.add_nuclide("Cr52", 1.585057e-01)
m335.add_nuclide("Cr53", 1.797328e-02)
m335.add_nuclide("Cr54", 4.473929e-03)
m335.add_nuclide("Ni58", 6.655131e-02)
m335.add_nuclide("Ni60", 2.563531e-02)
m335.add_nuclide("Ni61", 1.114353e-03)
m335.add_nuclide("Ni62", 3.553144e-03)
m335.add_nuclide("Ni64", 9.047584e-04)
m335.add_nuclide("Fe54", 3.908977e-02)
m335.add_nuclide("Fe56", 6.136258e-01)
m335.add_nuclide("Fe57", 1.417130e-02)
m335.add_nuclide("Fe58", 1.885939e-03)
