# 121 - Ethylene Glycol
# Density = 1.114 g/cm3 at 20C and formula from http://www.matweb.com/search/DataSheet.aspx?MatGUID=5e94ad885e9f4c82a50146ae8cb34801.
# Also at NIH PubChem https://pubchem.ncbi.nlm.nih.gov/compound/174
# Table 51.120 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m121 = EMaterial(name="Ethylene Glycol", color=(219, 49, 91))
m121.set_density("g/cm3", 1.114000)
m121.add_nuclide("H1", 5.999310e-01)
m121.add_nuclide("H2", 6.900000e-05)
m121.add_nuclide("C12", 1.978600e-01)
m121.add_nuclide("C13", 2.140000e-03)
m121.add_nuclide("O16", 1.995140e-01)
m121.add_nuclide("O17", 7.600000e-05)
m121.add_nuclide("O18", 4.100000e-04)
