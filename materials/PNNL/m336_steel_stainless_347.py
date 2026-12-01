# 336 - Steel, Stainless 347
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S34700 - Type 347.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=cecb69a2b862447f9c748c2e22cc0210

from elsa import EMaterial

m336 = EMaterial(name="Steel, Stainless 347", color=(66, 66, 66))
m336.set_density("g/cm3", 8.000000)
m336.add_nuclide("C12", 3.614290e-03)
m336.add_nuclide("C13", 3.909117e-05)
m336.add_nuclide("Mn55", 1.996763e-02)
m336.add_nuclide("P31", 7.968713e-04)
m336.add_nuclide("S32", 4.874204e-04)
m336.add_nuclide("S33", 3.848461e-06)
m336.add_nuclide("S34", 2.180794e-05)
m336.add_nuclide("S36", 5.131281e-08)
m336.add_nuclide("Si28", 1.801086e-02)
m336.add_nuclide("Si29", 9.149657e-04)
m336.add_nuclide("Si30", 6.038578e-04)
m336.add_nuclide("Cr50", 8.250137e-03)
m336.add_nuclide("Cr52", 1.590957e-01)
m336.add_nuclide("Cr53", 1.804017e-02)
m336.add_nuclide("Cr54", 4.490581e-03)
m336.add_nuclide("Ni58", 6.679902e-02)
m336.add_nuclide("Ni60", 2.573073e-02)
m336.add_nuclide("Ni61", 1.118501e-03)
m336.add_nuclide("Ni62", 3.566369e-03)
m336.add_nuclide("Ni64", 9.081260e-04)
m336.add_nuclide("Nb93", 5.608513e-03)
m336.add_nuclide("Fe54", 3.868989e-02)
m336.add_nuclide("Fe56", 6.073486e-01)
m336.add_nuclide("Fe57", 1.402633e-02)
m336.add_nuclide("Fe58", 1.866647e-03)
