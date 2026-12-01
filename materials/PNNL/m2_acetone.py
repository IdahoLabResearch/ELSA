# 2 - Acetone
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=100.
# Formula from http://www.matweb.com/search/DataSheet.aspx?MatGUID=1f9fd4a5357e428f9a82e750f4fbbf0e.
# Formula and density = 0.7845 in CRC Handbook of Chemistry and Physics, 89th edition, page 3-4, available at http://www.hbcpnetbase.com/.

from elsa import EMaterial

m2 = EMaterial(name="Acetone", color=(126, 191, 19))
m2.set_density("g/cm3", 0.789900)
m2.add_nuclide("H1", 5.999310e-01)
m2.add_nuclide("H2", 6.900000e-05)
m2.add_nuclide("C12", 2.967900e-01)
m2.add_nuclide("C13", 3.210000e-03)
m2.add_nuclide("O16", 9.975700e-02)
m2.add_nuclide("O17", 3.800000e-05)
m2.add_nuclide("O18", 2.050000e-04)
