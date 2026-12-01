# 246 - Paper, News print
# Cellulose is a natural organic compound plant cell walls. It forms the basis of paper and cardboard.
# PubChem.ncbi.nlm.nih.gov lists the molecular formula as (C6H10O5)n or C12H22O11 with a density range of 1.27-1.61 g/cm^3.Densities for paper are given at http://www.paperonweb.com/density.htm,  the average density is used for news print paper

from elsa import EMaterial

m246 = EMaterial(name="Paper, News print", color=(105, 69, 158))
m246.set_density("g/cm3", 0.650000)
m246.add_nuclide("H1", 4.761357e-01)
m246.add_nuclide("H2", 5.476190e-05)
m246.add_nuclide("C12", 2.826571e-01)
m246.add_nuclide("C13", 3.057143e-03)
m246.add_nuclide("O16", 2.375167e-01)
m246.add_nuclide("O17", 9.047619e-05)
m246.add_nuclide("O18", 4.880952e-04)
