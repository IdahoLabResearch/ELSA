# 26 - Beryllium Carbide
# Formula and density from CRC Handbook of Chemistry and Physics, 89th edition, page 4-51.
# Formula and density confirmed at Matweb http://www.matweb.com/search/DataSheet.aspx?MatGUID=5b6377199dd340719c9f58640e6dac5f
# Density also in Table 51.14 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m26 = EMaterial(name="Beryllium Carbide", color=(166, 3, 252))
m26.set_density("g/cm3", 1.900000)
m26.add_nuclide("Be9", 6.666667e-01)
m26.add_nuclide("C12", 3.297667e-01)
m26.add_nuclide("C13", 3.566667e-03)
