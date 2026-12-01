# 314 - Silicon Dioxide (Silica)
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=245. Density of regular sand is 1.59 g/cm3, of dry sand is 1.76, and of fine sand is 2.00 g/cm3 based on www.powderhandling.com.au/bulk-density-chart/.
# CRC 100th edition (Internet Version 2019) also states density of 2.648 g/cm3 for alpha-quartz and lists five versions of SiO2 with densities of 2.196, 2.265, 2.334, 2.533, and 2.648 g/cm3.
# AmericanElements.com lists a density of 2533 kg/m3.

from elsa import EMaterial

m314 = EMaterial(name="Silicon Dioxide (Silica)", color=(11, 9, 113))
m314.set_density("g/cm3", 2.320000)
m314.add_nuclide("O16", 6.650467e-01)
m314.add_nuclide("O17", 2.533333e-04)
m314.add_nuclide("O18", 1.366667e-03)
m314.add_nuclide("Si28", 3.074100e-01)
m314.add_nuclide("Si29", 1.561667e-02)
m314.add_nuclide("Si30", 1.030667e-02)
