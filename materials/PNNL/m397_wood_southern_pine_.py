# 397 - Wood (Southern Pine)
# Density = 0.64 g/cm3 is average for southern pine, density for ash (black) = 0.55, ash (white) = 0.67,balsa = 0.125, birch = 0.71, ceder = 0.35, cherry = 0.43, fir (douglas) = 0.51, elm = 0.56, hickory = 0.77, mahogany = 0.70, maple (sugar) = 0.68, maple (white) = 0.53, oak (black or red) = 0.67, oak (white) = 0.77,  pine (white) = 0.43, pine (yellow) = 0.71, poplar = 0.43, redwood = 0.42, spruce = 0.45, walnut = 0.59 based on Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers, E. A. Avallone and T. Baumeister III, 10th edition.
# Density of course sawdust = 0.29 g/cm3, of fine sawdust = 0.40 g/cm3 based on https://www.engineeringtoolbox.com/wood-density-d_40.html.
# Weight fractions are from Mechanical Engineer's Reference Book, 12th Ed., edited by Edward H. Smith, 1998, Elsevier.
# Compositions for 6 different types of wood are given in Table 51.116 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Plywood density = 0.58 g/cm3 based on 3.0 lb/ft2 for 1 thick plywood (Table 6.7.13 of Mark's Standard
# Handbook for Mechanical Engineers, 10th edition).
# Plywood density = 0.42 to 0.68 g/cm3 for 9 types of plywood in Table 51.115 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# See Table 11-15, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for green and dry densities.

from elsa import EMaterial

m397 = EMaterial(name="Wood (Southern Pine)", color=(54, 34, 66))
m397.set_density("g/cm3", 0.640000)
m397.add_nuclide("H1", 4.623598e-01)
m397.add_nuclide("H2", 5.317749e-05)
m397.add_nuclide("C12", 3.199359e-01)
m397.add_nuclide("C13", 3.460340e-03)
m397.add_nuclide("N14", 2.762865e-03)
m397.add_nuclide("N15", 1.009357e-05)
m397.add_nuclide("O16", 2.082751e-01)
m397.add_nuclide("O17", 7.933732e-05)
m397.add_nuclide("O18", 4.280040e-04)
m397.add_nuclide("Mg24", 5.049071e-04)
m397.add_nuclide("Mg25", 6.392038e-05)
m397.add_nuclide("Mg26", 7.037634e-05)
m397.add_nuclide("S32", 1.150527e-03)
m397.add_nuclide("S33", 9.084062e-06)
m397.add_nuclide("S34", 5.147635e-05)
m397.add_nuclide("S36", 1.211208e-07)
m397.add_nuclide("K39", 3.705720e-04)
m397.add_nuclide("K40", 4.649132e-08)
m397.add_nuclide("K41", 2.674324e-05)
m397.add_nuclide("Ca40", 3.757901e-04)
m397.add_nuclide("Ca42", 2.508085e-06)
m397.add_nuclide("Ca43", 5.233252e-07)
m397.add_nuclide("Ca44", 8.086344e-06)
m397.add_nuclide("Ca46", 1.550593e-08)
m397.add_nuclide("Ca48", 7.249023e-07)
