# 16 - Anthracene
# https://webbook.nist.gov/cgi/inchi?ID=C120127&Mask=10
# https://en.wikipedia.org/wiki/Anthracene (density of 1.28g/cm3)
# https://pubchem.ncbi.nlm.nih.gov/compound/Anthracene
# https://deq.mt.gov/Portals/112/Land/hazwaste/documents/Anthracene.pdf (density of 1.25g)

from elsa import EMaterial

m16 = EMaterial(name="Anthracene", color=(253, 219, 81))
m16.set_density("g/cm3", 1.280000)
m16.add_nuclide("H1", 4.166188e-01)
m16.add_nuclide("H2", 4.791667e-05)
m16.add_nuclide("C12", 5.770917e-01)
m16.add_nuclide("C13", 6.241667e-03)
