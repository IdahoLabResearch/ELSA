# 277 - Polypropylene (PP)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=225.
# Formula = C3H6 from Polymer Handbook, J. Brandrup et al, 4th edition, 2005, John Wiley & Sons.
# Wikipedia lists densities of 0.855 g/cm3 for amorphous and 0.946 g/cm3 for crystalline forms.
# MatWeb.com lists many varieties covering a range of densities from 0.780 to 2.80 g/cm3.

from elsa import EMaterial

m277 = EMaterial(name="Polypropylene (PP)", color=(237, 59, 68))
m277.set_density("g/cm3", 0.900000)
m277.add_nuclide("H1", 6.665900e-01)
m277.add_nuclide("H2", 7.666667e-05)
m277.add_nuclide("C12", 3.297667e-01)
m277.add_nuclide("C13", 3.566667e-03)
