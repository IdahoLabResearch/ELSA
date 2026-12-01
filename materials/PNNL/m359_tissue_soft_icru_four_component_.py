# 359 - Tissue, Soft (ICRU four component)
# Four-component soft tissue based on International Commission on Radiation Units and Measurements (ICRU).  Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=262.

from elsa import EMaterial

m359 = EMaterial(name="Tissue, Soft (ICRU four component)", color=(248, 168, 168))
m359.set_density("g/cm3", 1.000000)
m359.add_nuclide("H1", 6.308551e-01)
m359.add_nuclide("H2", 7.255668e-05)
m359.add_nuclide("C12", 5.747187e-02)
m359.add_nuclide("C13", 6.216001e-04)
m359.add_nuclide("N14", 1.162567e-02)
m359.add_nuclide("N15", 4.247204e-05)
m359.add_nuclide("O16", 2.985834e-01)
m359.add_nuclide("O17", 1.137381e-04)
m359.add_nuclide("O18", 6.135869e-04)
