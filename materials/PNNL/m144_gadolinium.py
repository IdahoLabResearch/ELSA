# 144 - Gadolinium
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=064.

from elsa import EMaterial

m144 = EMaterial(name="Gadolinium", color=(132, 72, 0))
m144.set_density("g/cm3", 7.900400)
m144.add_nuclide("Gd152", 2.000000e-03)
m144.add_nuclide("Gd154", 2.180000e-02)
m144.add_nuclide("Gd155", 1.480000e-01)
m144.add_nuclide("Gd156", 2.047000e-01)
m144.add_nuclide("Gd157", 1.565000e-01)
m144.add_nuclide("Gd158", 2.484000e-01)
m144.add_nuclide("Gd160", 2.186000e-01)
