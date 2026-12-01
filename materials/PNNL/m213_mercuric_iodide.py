# 213 - Mercuric Iodide
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=196.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-76, for Mercury (II) Iodide.
# MatWeb Material Property Data www.matweb.com lists density of 6.28 g/cm3 for ‘mercury (II) iodide’.

from elsa import EMaterial

m213 = EMaterial(name="Mercuric Iodide", color=(16, 218, 117))
m213.set_density("g/cm3", 6.360000)
m213.add_nuclide("I127", 6.666667e-01)
m213.add_nuclide("Hg196", 5.000000e-04)
m213.add_nuclide("Hg198", 3.323333e-02)
m213.add_nuclide("Hg199", 5.623333e-02)
m213.add_nuclide("Hg200", 7.700000e-02)
m213.add_nuclide("Hg201", 4.393333e-02)
m213.add_nuclide("Hg202", 9.953333e-02)
m213.add_nuclide("Hg204", 2.290000e-02)
