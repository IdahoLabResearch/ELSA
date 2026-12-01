# 268 - Plutonium, DOE 3013 WGPu
# Plutonium isotopics from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 of Isotopic mix and specific thermal power for various grades of plutonium oxide.
# Density = 19.84 g/cm3 for alpha plutonium from physics.nist.gov/cgi-bin/Star/compos.pl?matno=094.
# There are six different phases for solid Pu at different temperatures.  These have significantly different densities (S�derlind P. 2001 at http://iopscience.iop.org/0295-5075/55/4/525/fulltext).  Density = 16.63 g/cm3, for molten Pu (Page 4-141 of CRC Handbook of Chemistry and Physics, 89th Edition).

from elsa import EMaterial

m268 = EMaterial(name="Plutonium, DOE 3013 WGPu", color=(149, 149, 29))
m268.set_density("g/cm3", 19.840000)
m268.add_nuclide("Pu238", 5.022504e-04)
m268.add_nuclide("Pu239", 9.352691e-01)
m268.add_nuclide("Pu240", 5.976684e-02)
m268.add_nuclide("Pu241", 3.967877e-03)
m268.add_nuclide("Pu242", 4.939317e-04)
