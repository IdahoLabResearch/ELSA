# 330 - Steel, Stainless 302
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S30200 - Type 302.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=e6ecda4597d24966bfd73ea4638beb57

from elsa import EMaterial

m330 = EMaterial(name="Steel, Stainless 302", color=(134, 134, 134))
m330.set_density("g/cm3", 7.860000)
m330.add_nuclide("C12", 6.710494e-03)
m330.add_nuclide("C13", 7.257888e-05)
m330.add_nuclide("Mn55", 1.977228e-02)
m330.add_nuclide("P31", 7.890753e-04)
m330.add_nuclide("S32", 4.826518e-04)
m330.add_nuclide("S33", 3.810810e-06)
m330.add_nuclide("S34", 2.159459e-05)
m330.add_nuclide("S36", 5.081080e-08)
m330.add_nuclide("Si28", 1.783466e-02)
m330.add_nuclide("Si29", 9.060143e-04)
m330.add_nuclide("Si30", 5.979501e-04)
m330.add_nuclide("Cr50", 8.169424e-03)
m330.add_nuclide("Cr52", 1.575392e-01)
m330.add_nuclide("Cr53", 1.786368e-02)
m330.add_nuclide("Cr54", 4.446648e-03)
m330.add_nuclide("Ni58", 5.669615e-02)
m330.add_nuclide("Ni60", 2.183914e-02)
m330.add_nuclide("Ni61", 9.493359e-04)
m330.add_nuclide("Ni62", 3.026982e-03)
m330.add_nuclide("Ni64", 7.707785e-04)
m330.add_nuclide("N14", 3.863452e-03)
m330.add_nuclide("N15", 1.411434e-05)
m330.add_nuclide("Fe54", 3.960747e-02)
m330.add_nuclide("Fe56", 6.217526e-01)
m330.add_nuclide("Fe57", 1.435898e-02)
m330.add_nuclide("Fe58", 1.910916e-03)
