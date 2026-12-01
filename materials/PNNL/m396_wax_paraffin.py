# 396 - Wax, Paraffin
# Paraffin wax is a solid mixture of hydrocarbons with an approximation of C25H52 (pentacosane).
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov
# density 0.812 g/cu cm at 20 °C Haynes, W.M. (ed.). CRC Handbook of Chemistry and Physics. 95th Edition. CRC Press LLC, Boca Raton: FL 2014-2015, p. 3-436

from elsa import EMaterial

m396 = EMaterial(name="Wax, Paraffin", color=(93, 166, 227))
m396.set_density("g/cm3", 0.812000)
m396.add_nuclide("H1", 6.752470e-01)
m396.add_nuclide("H2", 7.766234e-05)
m396.add_nuclide("C12", 3.212013e-01)
m396.add_nuclide("C13", 3.474026e-03)
