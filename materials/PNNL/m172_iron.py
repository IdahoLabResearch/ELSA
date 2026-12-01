# 172 - Iron
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=026.

from elsa import EMaterial

m172 = EMaterial(name="Iron", color=(108, 158, 158))
m172.set_density("g/cm3", 7.874000)
m172.add_nuclide("Fe54", 5.845000e-02)
m172.add_nuclide("Fe56", 9.175400e-01)
m172.add_nuclide("Fe57", 2.119000e-02)
m172.add_nuclide("Fe58", 2.820000e-03)
