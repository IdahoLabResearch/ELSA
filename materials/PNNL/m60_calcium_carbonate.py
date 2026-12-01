# 60 - Calcium Carbonate
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=129.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-54.
# http://www.matweb.com/search/DataSheet.aspx?MatGUID=bea4bfa9c8bd462093d50da5eebe78ac  Matweb gives density range of 2.72 to 2.81.
# Calcium carbonate is the mineral calcite, which is the main constituent of limestone, which is a sedimentary rock (http://en.wikipedia.org/wiki/Limestone).

from elsa import EMaterial

m60 = EMaterial(name="Calcium Carbonate", color=(72, 20, 191))
m60.set_density("g/cm3", 2.800000)
m60.add_nuclide("C12", 1.978600e-01)
m60.add_nuclide("C13", 2.140000e-03)
m60.add_nuclide("O16", 5.985420e-01)
m60.add_nuclide("O17", 2.280000e-04)
m60.add_nuclide("O18", 1.230000e-03)
m60.add_nuclide("Ca40", 1.938820e-01)
m60.add_nuclide("Ca42", 1.294000e-03)
m60.add_nuclide("Ca43", 2.700000e-04)
m60.add_nuclide("Ca44", 4.172000e-03)
m60.add_nuclide("Ca46", 8.000000e-06)
m60.add_nuclide("Ca48", 3.740000e-04)
