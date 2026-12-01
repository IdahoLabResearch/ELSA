# 270 - Plutonium, Power Grade
# Plutonium isotopics from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.
# Density = 19.84 g/cm3 for alpha plutonium from physics.nist.gov/cgi-bin/Star/compos.pl?matno=094.
# There are six different phases for solid Pu at different temperatures.  These have significantly different densities (S�derlind P. 2001 at http://iopscience.iop.org/0295-5075/55/4/525/fulltext).  Density = 16.63 g/cm3, for molten Pu (Page 4-141 of CRC Handbook of Chemistry and Physics, 89th Edition).

from elsa import EMaterial

m270 = EMaterial(name="Plutonium, Power Grade", color=(140, 140, 25))
m270.set_density("g/cm3", 19.840000)
m270.add_nuclide("Pu238", 9.963856e-03)
m270.add_nuclide("Pu239", 6.251904e-01)
m270.add_nuclide("Pu240", 2.173746e-01)
m270.add_nuclide("Pu241", 1.180746e-01)
m270.add_nuclide("Pu242", 2.939648e-02)
