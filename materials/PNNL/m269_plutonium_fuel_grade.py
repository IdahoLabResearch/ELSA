# 269 - Plutonium, Fuel Grade
# Plutonium isotopics from DOE-STD-3013-2018, DOE Standard: Stabilization, Packaging, and Storage of Plutonium-Bearing Materials.  Data taken from Table B-10 Isotopic mix and specific thermal power for various grades of plutonium oxide.
# Density = 19.84 g/cm3 for alpha plutonium from physics.nist.gov/cgi-bin/Star/compos.pl?matno=094.
# There are six different phases for solid Pu at different temperatures.  These have significantly different densities (S�derlind P. 2001 at http://iopscience.iop.org/0295-5075/55/4/525/fulltext).  Density = 16.63 g/cm3, for molten Pu (Page 4-141 of CRC Handbook of Chemistry and Physics, 89th Edition).

from elsa import EMaterial

m269 = EMaterial(name="Plutonium, Fuel Grade", color=(90, 90, 0))
m269.set_density("g/cm3", 19.840000)
m269.add_nuclide("Pu238", 1.004869e-03)
m269.add_nuclide("Pu239", 8.615638e-01)
m269.add_nuclide("Pu240", 1.195775e-01)
m269.add_nuclide("Pu241", 1.587733e-02)
m269.add_nuclide("Pu242", 1.976452e-03)
