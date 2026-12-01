# 339 - Steel, Stainless 440B
# Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought, TABLE 1 Chemical Requirements. UNS Designation S44003 - Type 440B.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=704ebd5797b944898f5cf39260fecce0

from elsa import EMaterial

m339 = EMaterial(name="Steel, Stainless 440B", color=(117, 117, 117))
m339.set_density("g/cm3", 7.800000)
m339.add_nuclide("C12", 3.719952e-02)
m339.add_nuclide("C13", 4.023399e-04)
m339.add_nuclide("Mn55", 9.671235e-03)
m339.add_nuclide("P31", 6.861533e-04)
m339.add_nuclide("S32", 4.721600e-04)
m339.add_nuclide("S33", 3.727971e-06)
m339.add_nuclide("S34", 2.112517e-05)
m339.add_nuclide("S36", 4.970628e-08)
m339.add_nuclide("Si28", 1.744697e-02)
m339.add_nuclide("Si29", 8.863195e-04)
m339.add_nuclide("Si30", 5.849519e-04)
m339.add_nuclide("Cr50", 7.547846e-03)
m339.add_nuclide("Cr52", 1.455527e-01)
m339.add_nuclide("Cr53", 1.650451e-02)
m339.add_nuclide("Cr54", 4.108322e-03)
m339.add_nuclide("Mo92", 6.034441e-04)
m339.add_nuclide("Mo94", 3.800078e-04)
m339.add_nuclide("Mo95", 6.578496e-04)
m339.add_nuclide("Mo96", 6.923202e-04)
m339.add_nuclide("Mo97", 3.986967e-04)
m339.add_nuclide("Mo98", 1.012939e-03)
m339.add_nuclide("Mo100", 4.078335e-04)
m339.add_nuclide("Fe54", 4.411566e-02)
m339.add_nuclide("Fe56", 6.925215e-01)
m339.add_nuclide("Fe57", 1.599334e-02)
m339.add_nuclide("Fe58", 2.128420e-03)
