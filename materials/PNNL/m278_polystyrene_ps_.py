# 278 - Polystyrene (PS)
# Density from physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html.
# Abbreviated PS (en.wikipedia.org/wiki/Polystyrene) and called Styrofoam (en.wikipedia.org/wiki/Styrofoam).
# Formula = C8H8 from Polymer Handbook, J. Brandrup et al, 4th edition, 2005, John Wiley & Sons.
# MatWeb.com lists density range of 1.03-1.10 g/cm3 for extruded polystryrene. Expanded polystryrene can be as low as 0.00170 g/cm3.

from elsa import EMaterial

m278 = EMaterial(name="Polystyrene (PS)", color=(181, 192, 206))
m278.set_density("g/cm3", 1.060000)
m278.add_nuclide("H1", 4.999425e-01)
m278.add_nuclide("H2", 5.750000e-05)
m278.add_nuclide("C12", 4.946500e-01)
m278.add_nuclide("C13", 5.350000e-03)
