# 40 - Boric Acid
# Formula and density (1.5 g/cm3) in CRC Handbook of Chemistry and Physics, 89th edition, page 4-53.
# Also at http://www.matweb.com/search/DataSheet.aspx?MatGUID=333ef3745d6b4128a1255988669596e8.
# Weight fractions from  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# Density = 1.435 g/cm3  in LA-UR-09-00380
# Also at http://en.wikipedia.org/wiki/Boric_acid.

from elsa import EMaterial

m40 = EMaterial(name="Boric Acid", color=(251, 16, 251))
m40.set_density("g/cm3", 1.500000)
m40.add_nuclide("H1", 4.285221e-01)
m40.add_nuclide("H2", 4.928571e-05)
m40.add_nuclide("B10", 2.842857e-02)
m40.add_nuclide("B11", 1.144286e-01)
m40.add_nuclide("O16", 4.275300e-01)
m40.add_nuclide("O17", 1.628571e-04)
m40.add_nuclide("O18", 8.785714e-04)
