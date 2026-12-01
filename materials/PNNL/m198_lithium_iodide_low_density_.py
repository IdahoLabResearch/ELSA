# 198 - Lithium Iodide (low density)
# physics.nist.gov/cgi-bin/Star/compos.pl?matno=187 lists density of 3.494 g/cm3.

from elsa import EMaterial

m198 = EMaterial(name="Lithium Iodide (low density)", color=(13, 137, 250))
m198.set_density("g/cm3", 3.494000)
m198.add_nuclide("Li6", 3.795000e-02)
m198.add_nuclide("Li7", 4.620500e-01)
m198.add_nuclide("I127", 5.000000e-01)
