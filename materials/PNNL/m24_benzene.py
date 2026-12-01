# 24 - Benzene
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=115.
# Formula from http://www.matweb.com/search/DataSheet.aspx?MatGUID=e6a3974d195942d4941514c285151f10 but MatWeb density is 0.8765 g/cc

from elsa import EMaterial

m24 = EMaterial(name="Benzene", color=(12, 190, 148))
m24.set_density("g/cm3", 0.878650)
m24.add_nuclide("H1", 4.999425e-01)
m24.add_nuclide("H2", 5.750000e-05)
m24.add_nuclide("C12", 4.946500e-01)
m24.add_nuclide("C13", 5.350000e-03)
