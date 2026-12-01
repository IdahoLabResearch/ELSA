# 66 - Carbon Tetrachloride
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=135
# Same density and formula at http://www.matweb.com/search/DataSheet.aspx?MatGUID=b502c0e948c64229adfed45e890cb3c6

from elsa import EMaterial

m66 = EMaterial(name="Carbon Tetrachloride", color=(35, 35, 35))
m66.set_density("g/cm3", 1.594000)
m66.add_nuclide("C12", 1.978600e-01)
m66.add_nuclide("C13", 2.140000e-03)
m66.add_nuclide("Cl35", 6.060800e-01)
m66.add_nuclide("Cl37", 1.939200e-01)
