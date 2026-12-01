# 271 - Plutonium, Shefelbine WGPu
# Preliminary Evaluation of the Characteristics of Defense Transuranic Wastes, SAND78-1850, Table 4, Sandia National Laboratory, November 1978.
# Density = 19.84 g/cm3 for alpha plutonium from physics.nist.gov/cgi-bin/Star/compos.pl?matno=094.
# There are six different phases for solid Pu at different temperatures.  These have significantly different densities (Sderlind P. 2001 at http://iopscience.iop.org/0295-5075/55/4/525/fulltext).
# Density = 16.63 g/cm3 for molten Pu (Page 4-141 of CRC Handbook of Chemistry and Physics, 89th Edition).

from elsa import EMaterial

m271 = EMaterial(name="Plutonium, Shefelbine WGPu", color=(102, 102, 6))
m271.set_density("g/cm3", 19.840000)
m271.add_nuclide("Pu238", 3.013440e-04)
m271.add_nuclide("Pu239", 9.394508e-01)
m271.add_nuclide("Pu240", 5.677732e-02)
m271.add_nuclide("Pu241", 2.975846e-03)
m271.add_nuclide("Pu242", 2.963528e-04)
m271.add_nuclide("Am241", 1.983897e-04)
