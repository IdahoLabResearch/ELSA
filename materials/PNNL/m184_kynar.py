# 184 - Kynar
# Density = 1.78 to 1.80 at MatWeb Material Property Data www.matweb.com/search/DataSheet.aspx?MatGUID=8144c044f8a347739734597e0025a723.
# Trade name for Polyvinylidene Fluoride, abbreviated PVDF (en.wikipedia.org/wiki/Kynar).
# Formula = H2C2F2 from Polymer Handbook, J. Brandrup et al, 4th edition, 2005, John Wiley & Sons.

from elsa import EMaterial

m184 = EMaterial(name="Kynar", color=(202, 21, 107))
m184.set_density("g/cm3", 1.790000)
m184.add_nuclide("H1", 3.332950e-01)
m184.add_nuclide("H2", 3.833333e-05)
m184.add_nuclide("C12", 3.297667e-01)
m184.add_nuclide("C13", 3.566667e-03)
m184.add_nuclide("F19", 3.333333e-01)
