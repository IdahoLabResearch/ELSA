# 398 - Xenon
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=054.
# From Wikipedia Density (at STP)5.894 g/L when liquid (at b.p.)2.942 g/cm3[4]

from elsa import EMaterial

m398 = EMaterial(name="Xenon", color=(197, 93, 55))
m398.set_density("g/cm3", 0.005485)
m398.add_nuclide("Xe124", 9.520000e-04)
m398.add_nuclide("Xe126", 8.900000e-04)
m398.add_nuclide("Xe128", 1.910200e-02)
m398.add_nuclide("Xe129", 2.640060e-01)
m398.add_nuclide("Xe130", 4.071000e-02)
m398.add_nuclide("Xe131", 2.123240e-01)
m398.add_nuclide("Xe132", 2.690860e-01)
m398.add_nuclide("Xe134", 1.043570e-01)
m398.add_nuclide("Xe136", 8.857300e-02)
