# 159 - Glass, Plate
# Density = 2.40 g/cm3 and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=171.
# See Tables 12-16 and 12-17, Materials Data Book, by E.R. Parker, McGraw-Hill, 1967, for other types of glass.
# Density = 2.56 g/cm3 in Table 7.5 of Radiation Shielding by J.K. Shultis and R.E. Faw, Prentise-Hall, 1996.

from elsa import EMaterial

m159 = EMaterial(name="Glass, Plate", color=(203, 221, 126))
m159.set_density("g/cm3", 2.400000)
m159.add_nuclide("O16", 6.023881e-01)
m159.add_nuclide("O17", 2.294651e-04)
m159.add_nuclide("O18", 1.237904e-03)
m159.add_nuclide("Na23", 8.814443e-02)
m159.add_nuclide("Si28", 2.322127e-01)
m159.add_nuclide("Si29", 1.179659e-02)
m159.add_nuclide("Si30", 7.785496e-03)
m159.add_nuclide("Ca40", 5.448592e-02)
m159.add_nuclide("Ca42", 3.636479e-04)
m159.add_nuclide("Ca43", 7.587707e-05)
m159.add_nuclide("Ca44", 1.172441e-03)
m159.add_nuclide("Ca46", 2.248209e-06)
m159.add_nuclide("Ca48", 1.051038e-04)
