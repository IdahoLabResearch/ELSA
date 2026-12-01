# 350 - Tin
# Density from https://physics.nist.gov/cgi-bin/Star/compos.pl?mode=text&matno=050

from elsa import EMaterial

m350 = EMaterial(name="Tin", color=(95, 141, 54))
m350.set_density("g/cm3", 7.310000)
m350.add_nuclide("Sn112", 9.700000e-03)
m350.add_nuclide("Sn114", 6.600000e-03)
m350.add_nuclide("Sn115", 3.400000e-03)
m350.add_nuclide("Sn116", 1.454000e-01)
m350.add_nuclide("Sn117", 7.680000e-02)
m350.add_nuclide("Sn118", 2.422000e-01)
m350.add_nuclide("Sn119", 8.590000e-02)
m350.add_nuclide("Sn120", 3.258000e-01)
m350.add_nuclide("Sn122", 4.630000e-02)
m350.add_nuclide("Sn124", 5.790000e-02)
