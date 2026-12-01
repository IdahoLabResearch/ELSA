# 82 - Clay
# The element weight fractions are calculated based on the listed weight fractions of compounds in 19 clays from 8 regions in the world.  Data is from Applied Clay Science, p.461-473 of Vol.4 (1989), p.379-395 of Vol.5 (1991), p.247-266 and 463-477 of Vol.12 (1998), p.337-366 of Vol.15 (Oct.1999), as well as http://www.springerlink.com/content/u692183538748146/fulltext.pdf and https://www.mri.psu.edu/conferences/sint03/pdf/Zanelli_1_1.pdf.
# Density = 2.2 g/cm3 from Table 51.14 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.
# This is consistent with a density of 1.8 to 2.6 g/cm3 listed under minerals for marl clay in Table 6.1.5 of Mark's Standard Handbook for Mechanical Engineers, edited by E. A. Avallone and T. Baumeister III, 10th edition.
# There is a wide variation of densities for clay depending on the type of clay that is meant.  For example, densities for clay from 1.07 to 1.83 g/cm3 are listed at http://www.simetric.co.uk/si_materials.htm, densities from 0.48 to 0.96 g/cm3 are listed at http://www.powderandbulk.com/resources/bulk_density/material_bulk_density_chart_c.htm, and densities from 1.0 to 2.9 are listed in Table 51.59 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.

from elsa import EMaterial

m82 = EMaterial(name="Clay", color=(156, 101, 195))
m82.set_density("g/cm3", 2.200000)
m82.add_nuclide("O16", 6.317588e-01)
m82.add_nuclide("O17", 2.406531e-04)
m82.add_nuclide("O18", 1.298260e-03)
m82.add_nuclide("Na23", 6.922974e-03)
m82.add_nuclide("Mg24", 7.268464e-03)
m82.add_nuclide("Mg25", 9.201753e-04)
m82.add_nuclide("Mg26", 1.013113e-03)
m82.add_nuclide("Al27", 9.468794e-02)
m82.add_nuclide("Si28", 2.020949e-01)
m82.add_nuclide("Si29", 1.026658e-02)
m82.add_nuclide("Si30", 6.775723e-03)
m82.add_nuclide("P31", 7.632051e-05)
m82.add_nuclide("K39", 1.019272e-02)
m82.add_nuclide("K40", 1.278761e-06)
m82.add_nuclide("K41", 7.355826e-04)
m82.add_nuclide("Ca40", 9.592413e-03)
m82.add_nuclide("Ca42", 6.402132e-05)
m82.add_nuclide("Ca43", 1.335839e-05)
m82.add_nuclide("Ca44", 2.064119e-04)
m82.add_nuclide("Ca46", 3.958042e-07)
m82.add_nuclide("Ca48", 1.850384e-05)
m82.add_nuclide("Ti46", 1.683082e-04)
m82.add_nuclide("Ti47", 1.517834e-04)
m82.add_nuclide("Ti48", 1.503962e-03)
m82.add_nuclide("Ti49", 1.103694e-04)
m82.add_nuclide("Ti50", 1.056772e-04)
m82.add_nuclide("Mn55", 2.437045e-05)
m82.add_nuclide("Fe54", 8.058460e-04)
m82.add_nuclide("Fe56", 1.265006e-02)
m82.add_nuclide("Fe57", 2.921450e-04)
m82.add_nuclide("Fe58", 3.887914e-05)
