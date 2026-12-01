# 65 - Carbon Dioxide
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=134
# MatWeb gives density = 0.001799 g/cc http://www.matweb.com/search/datasheet.aspx?matguid=5d8d9e87288943928df12425308a822d

from elsa import EMaterial

m65 = EMaterial(name="Carbon Dioxide", color=(50, 50, 50))
m65.set_density("g/cm3", 0.001842)
m65.add_nuclide("C12", 3.297667e-01)
m65.add_nuclide("C13", 3.566667e-03)
m65.add_nuclide("O16", 6.650467e-01)
m65.add_nuclide("O17", 2.533333e-04)
m65.add_nuclide("O18", 1.366667e-03)
