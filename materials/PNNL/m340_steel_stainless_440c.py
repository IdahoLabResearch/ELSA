# 340 - Steel, Stainless 440C
# Active Standard ASTM A276/A276M - 16: Standard Specification for General Requirements for Steel Bars, Carbon and Alloy, Hot-Wrought, TABLE 1 Chemical Requirements. UNS Designation S44004 - Type 440C.
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=704ebd5797b944898f5cf39260fecce0

from elsa import EMaterial

m340 = EMaterial(name="Steel, Stainless 440C", color=(78, 78, 78))
m340.set_density("g/cm3", 7.800000)
m340.add_nuclide("C12", 4.658280e-02)
m340.add_nuclide("C13", 5.038269e-04)
m340.add_nuclide("Mn55", 9.575922e-03)
m340.add_nuclide("P31", 6.793910e-04)
m340.add_nuclide("S32", 4.675067e-04)
m340.add_nuclide("S33", 3.691231e-06)
m340.add_nuclide("S34", 2.091697e-05)
m340.add_nuclide("S36", 4.921641e-08)
m340.add_nuclide("Si28", 1.727502e-02)
m340.add_nuclide("Si29", 8.775845e-04)
m340.add_nuclide("Si30", 5.791870e-04)
m340.add_nuclide("Cr50", 7.473460e-03)
m340.add_nuclide("Cr52", 1.441182e-01)
m340.add_nuclide("Cr53", 1.634185e-02)
m340.add_nuclide("Cr54", 4.067833e-03)
m340.add_nuclide("Mo92", 5.974969e-04)
m340.add_nuclide("Mo94", 3.762627e-04)
m340.add_nuclide("Mo95", 6.513662e-04)
m340.add_nuclide("Mo96", 6.854972e-04)
m340.add_nuclide("Mo97", 3.947674e-04)
m340.add_nuclide("Mo98", 1.002956e-03)
m340.add_nuclide("Mo100", 4.038142e-04)
m340.add_nuclide("Fe54", 4.368089e-02)
m340.add_nuclide("Fe56", 6.856965e-01)
m340.add_nuclide("Fe57", 1.583572e-02)
m340.add_nuclide("Fe58", 2.107444e-03)
