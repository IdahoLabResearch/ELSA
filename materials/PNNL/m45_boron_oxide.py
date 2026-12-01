# 45 - Boron Oxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=122.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-53.
# http://www.matweb.com/search/datasheettext.aspx?matguid=329160a7a5554daf8005575640db71a3.

from elsa import EMaterial

m45 = EMaterial(name="Boron Oxide", color=(239, 4, 239))
m45.set_density("g/cm3", 1.812000)
m45.add_nuclide("B10", 7.960000e-02)
m45.add_nuclide("B11", 3.204000e-01)
m45.add_nuclide("O16", 5.985420e-01)
m45.add_nuclide("O17", 2.280000e-04)
m45.add_nuclide("O18", 1.230000e-03)
