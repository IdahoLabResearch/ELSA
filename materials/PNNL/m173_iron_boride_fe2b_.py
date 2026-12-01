# 173 - Iron Boride (Fe2B)
# Formula and density from MatWeb Material Property Data www.matweb.com, http://www.matweb.com/search/DataSheet.aspx?MatGUID=b9dbb726fb444cf4b6fcde21039e98bd
# Also see NIH PubChem https://pubchem.ncbi.nlm.nih.gov/compound/82789
# Formula for iron boride can be FeB or Fe2B.  See Iron boride (FeB) for naming conventions.

from elsa import EMaterial

m173 = EMaterial(name="Iron Boride (Fe2B)", color=(100, 150, 150))
m173.set_density("g/cm3", 7.300000)
m173.add_nuclide("B10", 6.633333e-02)
m173.add_nuclide("B11", 2.670000e-01)
m173.add_nuclide("Fe54", 3.896667e-02)
m173.add_nuclide("Fe56", 6.116933e-01)
m173.add_nuclide("Fe57", 1.412667e-02)
m173.add_nuclide("Fe58", 1.880000e-03)
