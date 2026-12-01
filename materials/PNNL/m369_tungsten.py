# 369 - Tungsten
# Density from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=074.

from elsa import EMaterial

m369 = EMaterial(name="Tungsten", color=(23, 190, 14))
m369.set_density("g/cm3", 19.300000)
m369.add_nuclide("W180", 1.200000e-03)
m369.add_nuclide("W182", 2.650000e-01)
m369.add_nuclide("W183", 1.431000e-01)
m369.add_nuclide("W184", 3.064000e-01)
m369.add_nuclide("W186", 2.843000e-01)
