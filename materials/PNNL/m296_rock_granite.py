# 296 - Rock, Granite
# The weight fractions are calculated based on the 11 compounds in granite listed in Table 3-4 of Petrology Igneous, Sedimentary, and Metamorphic by H. Blatt, R. J. Tracy, B. E. Owens, 3rd edition, 2006, Freeman.
# Average density of granite = 2.64 g/cm3 in Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers by E. A. Avallone and T Baumeister III, editors, 10th edition, 1996.
# Density = 2.69 g/cm3 for solid granite and 1.65 g/cm3 for broken granite at http://www.simetric.co.uk/si_materials.htm.
# Bulk density of crushed granite = 1.55 g/cm3 at http://www.powderandbulk.com/resources/bulk_density/material_bulk_density_chart_g.htm.
# Density for solid granite = 3.09 g/cm3 is an average of granite densities from 8 regions from page 53 of International Critical Tables of Numerical Data, Physics, Chemistry and Technology (1st Electronic Edition) edited by E.W. Washburn, 2003, Knovel online version available at http://totem.pnl.gov:2067/web/portal/browse/display?_EXT_KNOVEL_DISPLAY_bookid=735&VerticalID=0.
# Density = 2.65 g/cm3 in Table 51.64 of Reactor Handbook, 2nd edition, Vol. 1, Materials, by C. R. Tipton, 1960.

from elsa import EMaterial

m296 = EMaterial(name="Rock, Granite", color=(58, 44, 26))
m296.set_density("g/cm3", 2.690000)
m296.add_nuclide("O16", 6.062664e-01)
m296.add_nuclide("O17", 2.309424e-04)
m296.add_nuclide("O18", 1.245874e-03)
m296.add_nuclide("Na23", 2.074269e-02)
m296.add_nuclide("Mg24", 2.990914e-02)
m296.add_nuclide("Mg25", 3.786446e-03)
m296.add_nuclide("Mg26", 4.168877e-03)
m296.add_nuclide("Al27", 6.836226e-02)
m296.add_nuclide("Si28", 1.679996e-01)
m296.add_nuclide("Si29", 8.534512e-03)
m296.add_nuclide("Si30", 5.632595e-03)
m296.add_nuclide("P31", 1.047207e-03)
m296.add_nuclide("K39", 4.675559e-03)
m296.add_nuclide("K40", 5.865876e-07)
m296.add_nuclide("K41", 3.374232e-04)
m296.add_nuclide("Ca40", 3.666291e-02)
m296.add_nuclide("Ca42", 2.446942e-04)
m296.add_nuclide("Ca43", 5.105675e-05)
m296.add_nuclide("Ca44", 7.889213e-04)
m296.add_nuclide("Ca46", 1.512793e-06)
m296.add_nuclide("Ca48", 7.072305e-05)
m296.add_nuclide("Ti46", 4.223491e-04)
m296.add_nuclide("Ti47", 3.808821e-04)
m296.add_nuclide("Ti48", 3.774009e-03)
m296.add_nuclide("Ti49", 2.769586e-04)
m296.add_nuclide("Ti50", 2.651840e-04)
m296.add_nuclide("Mn55", 6.164097e-04)
m296.add_nuclide("Fe54", 1.958322e-03)
m296.add_nuclide("Fe56", 3.074147e-02)
m296.add_nuclide("Fe57", 7.099545e-04)
m296.add_nuclide("Fe58", 9.448191e-05)
