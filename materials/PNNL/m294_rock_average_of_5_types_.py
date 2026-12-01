# 294 - Rock (Average of 5 types)
# For gravel, http://www.simetric.co.uk/si_materials.htm lists bulk density = 1.52 g/cm3
# for loose dry gravel, 1.68 g/cm3 for dry gravel (1/4 to 2 inch), and 2.00 g/cm3 for wet gravel (1/4 to 2 inch).
# Density for gravel = 1.76 g/cm3 at http://www.powderandbulk.com/resources/bulk_density/material_bulk_density_chart_g.htm.
# Density of gravel = 1.44 to 1.92 g/cm3 in Table 51.65 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# Weight fractions for each of the 5 types of rock from the following: Tables 3-4 and 7.1 of Petrology, Igneous, Sedimentary, and Metamorphic by Harvey Blatt, Robert J. Tracy, and Brent E. Owens, 3rd edition, 2006,
# H. Blatt and E.G. Ehlers, 'Petrology Igneous, Sedimentary, and Metamorphic', W.H. Freemand and Co., 1982,
# Hillier, S., 2006, Appendix A. Mineralogical and chemical data, in GM Reeves, I Sims, and JC Cripps eds., Clay materials used in construction: London, Geological Society, Engineering Geology Special Publications Volume 21, p. 449-459.
# Shaw D.B. & Weaver C.E. 1965. The mineralogical composition of shales. J. Sed. Pet. 35, 213-222,
# https://www.claysandminerals.com/materials/shales.

from elsa import EMaterial

m294 = EMaterial(name="Rock (Average of 5 types)", color=(62, 48, 30))
m294.set_density("g/cm3", 2.662000)
m294.add_nuclide("H1", 2.704857e-02)
m294.add_nuclide("H2", 3.110943e-06)
m294.add_nuclide("C12", 9.749618e-02)
m294.add_nuclide("C13", 1.054492e-03)
m294.add_nuclide("O16", 5.601519e-01)
m294.add_nuclide("O17", 2.133762e-04)
m294.add_nuclide("O18", 1.151109e-03)
m294.add_nuclide("Na23", 1.211885e-02)
m294.add_nuclide("Mg24", 2.138950e-02)
m294.add_nuclide("Mg25", 2.707875e-03)
m294.add_nuclide("Mg26", 2.981370e-03)
m294.add_nuclide("Al27", 4.313522e-02)
m294.add_nuclide("Si28", 1.362565e-01)
m294.add_nuclide("Si29", 6.921935e-03)
m294.add_nuclide("Si30", 4.568329e-03)
m294.add_nuclide("P31", 3.067361e-04)
m294.add_nuclide("S32", 5.336566e-03)
m294.add_nuclide("S33", 4.213522e-05)
m294.add_nuclide("S34", 2.387662e-04)
m294.add_nuclide("S36", 5.618029e-07)
m294.add_nuclide("K39", 8.086857e-03)
m294.add_nuclide("K40", 1.014563e-06)
m294.add_nuclide("K41", 5.836079e-04)
m294.add_nuclide("Ca40", 5.241829e-02)
m294.add_nuclide("Ca42", 3.498482e-04)
m294.add_nuclide("Ca43", 7.299769e-05)
m294.add_nuclide("Ca44", 1.127949e-03)
m294.add_nuclide("Ca46", 2.162894e-06)
m294.add_nuclide("Ca48", 1.011153e-04)
m294.add_nuclide("Ti46", 1.249224e-04)
m294.add_nuclide("Ti47", 1.126573e-04)
m294.add_nuclide("Ti48", 1.116276e-03)
m294.add_nuclide("Ti49", 8.191881e-05)
m294.add_nuclide("Ti50", 7.843612e-05)
m294.add_nuclide("Mn55", 1.645975e-04)
m294.add_nuclide("Fe54", 7.279516e-04)
m294.add_nuclide("Fe56", 1.142728e-02)
m294.add_nuclide("Fe57", 2.639058e-04)
m294.add_nuclide("Fe58", 3.512102e-05)
