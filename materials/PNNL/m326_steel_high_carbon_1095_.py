# 326 - Steel, High Carbon (1095)
# 'Active Standard ASTM A29/A29M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Grade Designations and Chemical Compositions of Carbon Steel Bars, see grade designation 1095
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=21bc72229925455db41e3cea6bb7625a

from elsa import EMaterial

m326 = EMaterial(name="Steel, High Carbon (1095)", color=(95, 95, 95))
m326.set_density("g/cm3", 7.872000)
m326.add_nuclide("C12", 4.562832e-02)
m326.add_nuclide("C13", 4.935035e-04)
m326.add_nuclide("Mn55", 4.894752e-03)
m326.add_nuclide("P31", 6.945443e-04)
m326.add_nuclide("S32", 7.965567e-04)
m326.add_nuclide("S33", 6.289268e-06)
m326.add_nuclide("S34", 3.563918e-05)
m326.add_nuclide("S36", 8.385690e-08)
m326.add_nuclide("Fe54", 5.537847e-02)
m326.add_nuclide("Fe56", 8.693236e-01)
m326.add_nuclide("Fe57", 2.007647e-02)
m326.add_nuclide("Fe58", 2.671810e-03)
