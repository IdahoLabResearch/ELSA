# 266 - Plutonium, Aged WGPu (B: 10-13% Pu240)
# Plutonium isotopics from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.
# Density = 19.84 g/cm3 for alpha plutonium from physics.nist.gov/cgi-bin/Star/compos.pl?matno=094.
# There are six different phases for solid Pu at different temperatures.  These have significantly different densities (S�derlind P. 2001 at http://iopscience.iop.org/0295-5075/55/4/525/fulltext).  Density = 16.63 g/cm3, for molten Pu (Page 4-141 of CRC Handbook of Chemistry and Physics, 89th Edition).

from elsa import EMaterial

m266 = EMaterial(name="Plutonium, Aged WGPu (B: 10-13% Pu240)", color=(132, 132, 21))
m266.set_density("g/cm3", 19.840000)
m266.add_nuclide("Pu238", 8.965197e-04)
m266.add_nuclide("Pu239", 8.624058e-01)
m266.add_nuclide("Pu240", 1.166611e-01)
m266.add_nuclide("Pu241", 9.837059e-03)
m266.add_nuclide("Pu242", 1.665378e-03)
m266.add_nuclide("Am241", 8.534110e-03)
