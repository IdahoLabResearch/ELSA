# 61 - Calcium Fluoride
# Density = 3.18 g/cm3 and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=130.
# Density and formula from http://www.matweb.com/search/DataSheet.aspx?MatGUID=38f5aafee1374126a59bcf6894171bac
# Density = 3.19 g/cm3 on page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.

from elsa import EMaterial

m61 = EMaterial(name="Calcium Fluoride", color=(32, 10, 58))
m61.set_density("g/cm3", 3.180000)
m61.add_nuclide("F19", 6.666667e-01)
m61.add_nuclide("Ca40", 3.231367e-01)
m61.add_nuclide("Ca42", 2.156667e-03)
m61.add_nuclide("Ca43", 4.500000e-04)
m61.add_nuclide("Ca44", 6.953333e-03)
m61.add_nuclide("Ca46", 1.333333e-05)
m61.add_nuclide("Ca48", 6.233333e-04)
