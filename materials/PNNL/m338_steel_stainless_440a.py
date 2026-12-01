# 338 - Steel, Stainless 440A
# Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought, TABLE 1 Chemical Requirements. UNS Designation S44002 - Type 440A.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=704ebd5797b944898f5cf39260fecce0

from elsa import EMaterial

m338 = EMaterial(name="Steel, Stainless 440A", color=(83, 83, 83))
m338.set_density("g/cm3", 7.800000)
m338.add_nuclide("C12", 2.972140e-02)
m338.add_nuclide("C13", 3.214586e-04)
m338.add_nuclide("Mn55", 9.730362e-03)
m338.add_nuclide("P31", 6.903483e-04)
m338.add_nuclide("S32", 4.750466e-04)
m338.add_nuclide("S33", 3.750763e-06)
m338.add_nuclide("S34", 2.125432e-05)
m338.add_nuclide("S36", 5.001017e-08)
m338.add_nuclide("Si28", 1.755363e-02)
m338.add_nuclide("Si29", 8.917382e-04)
m338.add_nuclide("Si30", 5.885282e-04)
m338.add_nuclide("Cr50", 7.593992e-03)
m338.add_nuclide("Cr52", 1.464426e-01)
m338.add_nuclide("Cr53", 1.660541e-02)
m338.add_nuclide("Cr54", 4.133439e-03)
m338.add_nuclide("Mo92", 6.071334e-04)
m338.add_nuclide("Mo94", 3.823311e-04)
m338.add_nuclide("Mo95", 6.618715e-04)
m338.add_nuclide("Mo96", 6.965529e-04)
m338.add_nuclide("Mo97", 4.011342e-04)
m338.add_nuclide("Mo98", 1.019132e-03)
m338.add_nuclide("Mo100", 4.103269e-04)
m338.add_nuclide("Fe54", 4.448329e-02)
m338.add_nuclide("Fe56", 6.982925e-01)
m338.add_nuclide("Fe57", 1.612662e-02)
m338.add_nuclide("Fe58", 2.146157e-03)
