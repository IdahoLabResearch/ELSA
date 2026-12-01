# 328 - Steel, Medium Carbon (1045)
# 'Active Standard ASTM A29/A29M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought', TABLE 1 Grade Designations and Chemical Compositions of Carbon Steel Bars, see grade designation 1045
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=20fffdaa96f14dd98f5032c4014b9587

from elsa import EMaterial

m328 = EMaterial(name="Steel, Medium Carbon (1045)", color=(104, 104, 104))
m328.set_density("g/cm3", 7.872000)
m328.add_nuclide("C12", 2.256865e-02)
m328.add_nuclide("C13", 2.440964e-04)
m328.add_nuclide("Mn55", 8.977215e-03)
m328.add_nuclide("P31", 7.076823e-04)
m328.add_nuclide("S32", 8.116244e-04)
m328.add_nuclide("S33", 6.408235e-06)
m328.add_nuclide("S34", 3.631333e-05)
m328.add_nuclide("S36", 8.544314e-08)
m328.add_nuclide("Fe54", 5.650057e-02)
m328.add_nuclide("Fe56", 8.869381e-01)
m328.add_nuclide("Fe57", 2.048327e-02)
m328.add_nuclide("Fe58", 2.725947e-03)
