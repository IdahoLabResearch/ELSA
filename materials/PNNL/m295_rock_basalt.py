# 295 - Rock, Basalt
# The weight fractions are calculated based on the 11 compounds in basalt listed in Table 3-4 of Petrology Igneous, Sedimentary, and Metamorphic by H. Blatt, R. J. Tracy, B. E. Owens, 3rd edition, 2006, Freeman.
# Average density of basalt = 2.95 g/cm3 in Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers by E. A. Avallone and T Baumeister III, editors, 10th edition, 1996.
# Density = 3.01 g/cm3 for solid basalt and 1.95 g/cm3 for broken basalt at http://www.simetric.co.uk/si_materials.htm.
# Density for solid basalt = 3.09 g/cm3 is an average of basalt densities from 3 regions from page 52 of International Critical Tables of Numerical Data, Physics, Chemistry and Technology (1st Electronic Edition) edited by E.W. Washburn, 2003, Knovel online version available at http://totem.pnl.gov:2067/web/portal/browse/display?_EXT_KNOVEL_DISPLAY_bookid=735&VerticalID=0.
# Density = 2.7 to 3.2 g/cm3, and bulk density = 1.58 g/cm3, in Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers E. A. Avallone, editor, 1996.

from elsa import EMaterial

m295 = EMaterial(name="Rock, Basalt", color=(54, 40, 22))
m295.set_density("g/cm3", 3.010000)
m295.add_nuclide("O16", 6.283077e-01)
m295.add_nuclide("O17", 2.393385e-04)
m295.add_nuclide("O18", 1.291168e-03)
m295.add_nuclide("Na23", 2.471602e-02)
m295.add_nuclide("Mg24", 2.888068e-03)
m295.add_nuclide("Mg25", 3.656245e-04)
m295.add_nuclide("Mg26", 4.025526e-04)
m295.add_nuclide("Al27", 5.871255e-02)
m295.add_nuclide("Si28", 2.295245e-01)
m295.add_nuclide("Si29", 1.166003e-02)
m295.add_nuclide("Si30", 7.695368e-03)
m295.add_nuclide("P31", 3.510857e-04)
m295.add_nuclide("K39", 1.693357e-02)
m295.add_nuclide("K40", 2.124456e-06)
m295.add_nuclide("K41", 1.222052e-03)
m295.add_nuclide("Ca40", 6.530535e-03)
m295.add_nuclide("Ca42", 4.358585e-05)
m295.add_nuclide("Ca43", 9.094421e-06)
m295.add_nuclide("Ca44", 1.405256e-04)
m295.add_nuclide("Ca46", 2.694643e-07)
m295.add_nuclide("Ca48", 1.259746e-05)
m295.add_nuclide("Ti46", 6.432615e-05)
m295.add_nuclide("Ti47", 5.801049e-05)
m295.add_nuclide("Ti48", 5.748029e-04)
m295.add_nuclide("Ti49", 4.218236e-05)
m295.add_nuclide("Ti50", 4.038902e-05)
m295.add_nuclide("Mn55", 1.464681e-04)
m295.add_nuclide("Fe54", 4.690872e-04)
m295.add_nuclide("Fe56", 7.363666e-03)
m295.add_nuclide("Fe57", 1.700592e-04)
m295.add_nuclide("Fe58", 2.263175e-05)
