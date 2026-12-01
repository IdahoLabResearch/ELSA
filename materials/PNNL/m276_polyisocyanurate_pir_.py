# 276 - Polyisocyanurate (PIR)
# Acronyms per en.wikipedia.org/wiki/Polyisocyanurate.
# Formula from NIST Chemistry WebBook SRD 69 (webbook.nist.gov)
# Density = 0.0264, 0.0288, 0.048, 0.064, and 0.096 g/cm3 from Foam Products Corporation
# Density range = 33 to 320 kg/m3 from Kingspan (pipe insulation)
# Density = 0.0482 g/cm3 for nominal 3.0 lb/ft3 density on ISO-C1 datasheet available from Dyplast Products.  Nominal densities are available at 2.0, 2.5, 3, 4, and 6 lb/ft3.

from elsa import EMaterial

m276 = EMaterial(name="Polyisocyanurate (PIR)", color=(79, 98, 52))
m276.set_density("g/cm3", 0.048200)
m276.add_nuclide("H1", 3.447879e-01)
m276.add_nuclide("H2", 3.965517e-05)
m276.add_nuclide("C12", 5.117069e-01)
m276.add_nuclide("C13", 5.534483e-03)
m276.add_nuclide("N14", 6.871448e-02)
m276.add_nuclide("N15", 2.510345e-04)
m276.add_nuclide("O16", 6.879793e-02)
m276.add_nuclide("O17", 2.620690e-05)
m276.add_nuclide("O18", 1.413793e-04)
