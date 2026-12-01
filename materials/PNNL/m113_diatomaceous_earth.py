# 113 - Diatomaceous Earth
# Average bulk density of 16lb/cu ft or 0.2563 g/cm3 listed for diatomaceous earth at https://www.flexicon.com/Materials-Handled/Diatomaceous-Earth.html.
# Higher bulk densities from 22 - 24 lb/cu ft are listed at  https://www.grainger.com/ec/pdf/40CH71_2.pdf.
# Dry density of 1.98-2.5g/cm3 at https://www.sciencedirect.com/topics/engineering/diatomaceous-earth.
# Water content is typically 3 to 13 wt% based on http://www.mineengineer.com/mining/mineral/diatomaceous-earth.htm.  Based on this, the water content was assumed to be 8 wt%.
# The dry weight fractions are based on http://www.matweb.com/search/DataSheet.aspx?MatGUID=3f468dd193804209b8f28e6bdfdbb379&ckck=1.

from elsa import EMaterial

m113 = EMaterial(name="Diatomaceous Earth", color=(33, 202, 42))
m113.set_density("g/cm3", 0.256300)
m113.add_nuclide("H1", 1.512899e-01)
m113.add_nuclide("H2", 1.740034e-05)
m113.add_nuclide("O16", 5.803477e-01)
m113.add_nuclide("O17", 2.210693e-04)
m113.add_nuclide("O18", 1.192611e-03)
m113.add_nuclide("Na23", 7.330282e-03)
m113.add_nuclide("Mg24", 1.535217e-03)
m113.add_nuclide("Mg25", 1.943558e-04)
m113.add_nuclide("Mg26", 2.139857e-04)
m113.add_nuclide("Al27", 9.833865e-03)
m113.add_nuclide("Si28", 2.207469e-01)
m113.add_nuclide("Si29", 1.121412e-02)
m113.add_nuclide("Si30", 7.401077e-03)
m113.add_nuclide("K39", 4.498097e-03)
m113.add_nuclide("K40", 5.643235e-07)
m113.add_nuclide("K41", 3.246162e-04)
m113.add_nuclide("Ca40", 1.624965e-03)
m113.add_nuclide("Ca42", 1.084528e-05)
m113.add_nuclide("Ca43", 2.262926e-06)
m113.add_nuclide("Ca44", 3.496640e-05)
m113.add_nuclide("Ca46", 6.704966e-08)
m113.add_nuclide("Ca48", 3.134572e-06)
m113.add_nuclide("Fe54", 1.146772e-04)
m113.add_nuclide("Fe56", 1.800186e-03)
m113.add_nuclide("Fe57", 4.157415e-05)
m113.add_nuclide("Fe58", 5.532756e-06)
