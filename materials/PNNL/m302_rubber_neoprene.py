# 302 - Rubber, Neoprene
# Density from physics.nist.gov/cgi-bin/Starcompos.pl?matno=244.
# Density = 1.23 g/cm3 for polychloroprene rubber from www.matweb.com/search/DataSheet.aspx?MatGUID=f3743816df954959b10cad28927578f0.

from elsa import EMaterial

m302 = EMaterial(name="Rubber, Neoprene", color=(109, 38, 114))
m302.set_density("g/cm3", 1.230000)
m302.add_nuclide("H1", 4.999425e-01)
m302.add_nuclide("H2", 5.750000e-05)
m302.add_nuclide("C12", 3.957200e-01)
m302.add_nuclide("C13", 4.280000e-03)
m302.add_nuclide("Cl35", 7.576000e-02)
m302.add_nuclide("Cl37", 2.424000e-02)
