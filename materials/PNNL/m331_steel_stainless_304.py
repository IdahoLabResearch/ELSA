# 331 - Steel, Stainless 304
# 'Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Chemical Requirements. UNS Designation S30400 - Type 304.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=abc4415b0f8b490387e3c922237098da

from elsa import EMaterial

m331 = EMaterial(name="Steel, Stainless 304", color=(91, 91, 91))
m331.set_density("g/cm3", 8.030000)
m331.add_nuclide("C12", 3.596574e-03)
m331.add_nuclide("C13", 3.889956e-05)
m331.add_nuclide("Mn55", 1.986975e-02)
m331.add_nuclide("P31", 7.929654e-04)
m331.add_nuclide("S32", 4.850312e-04)
m331.add_nuclide("S33", 3.829597e-06)
m331.add_nuclide("S34", 2.170105e-05)
m331.add_nuclide("S36", 5.106130e-08)
m331.add_nuclide("Si28", 1.792258e-02)
m331.add_nuclide("Si29", 9.104809e-04)
m331.add_nuclide("Si30", 6.008980e-04)
m331.add_nuclide("Cr50", 8.665793e-03)
m331.add_nuclide("Cr52", 1.671112e-01)
m331.add_nuclide("Cr53", 1.894907e-02)
m331.add_nuclide("Cr54", 4.716824e-03)
m331.add_nuclide("Ni58", 6.014097e-02)
m331.add_nuclide("Ni60", 2.316607e-02)
m331.add_nuclide("Ni61", 1.007017e-03)
m331.add_nuclide("Ni62", 3.210899e-03)
m331.add_nuclide("Ni64", 8.176105e-04)
m331.add_nuclide("Fe54", 3.904295e-02)
m331.add_nuclide("Fe56", 6.128908e-01)
m331.add_nuclide("Fe57", 1.415432e-02)
m331.add_nuclide("Fe58", 1.883680e-03)
