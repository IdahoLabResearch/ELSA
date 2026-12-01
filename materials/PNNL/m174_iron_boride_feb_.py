# 174 - Iron Boride (FeB)
# FeB can be called ferroboride (physics.nist.gov/cgi-bin/Star/compos.pl?matno=158), ferro boron (Table 51.11 of Reactor Handbook by Tipton), or iron boride, but iron boride can also refer to Fe2B (www.matweb.com and CRC Handbook of Chemistry and Physics, 89th edition, p.4-68).
# Density of FeB = 7.15 g/cm3 is from physics.nist.gov/cgi-bin/Star/compos.pl?matno=158.
# Density of FeB ~ 7 g/cm3 on page 4-68 of CRC Handbook of Chemistry and Physics, 89th edition.
# Density of FeB = 7.00 g/cm3 listed by MatWeb Material Property Data www.matweb.com

from elsa import EMaterial

m174 = EMaterial(name="Iron Boride (FeB)", color=(104, 154, 154))
m174.set_density("g/cm3", 7.150000)
m174.add_nuclide("B10", 9.950000e-02)
m174.add_nuclide("B11", 4.005000e-01)
m174.add_nuclide("Fe54", 2.922500e-02)
m174.add_nuclide("Fe56", 4.587700e-01)
m174.add_nuclide("Fe57", 1.059500e-02)
m174.add_nuclide("Fe58", 1.410000e-03)
