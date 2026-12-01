# 162 - Gypsum (Plaster of Paris)
# Density = 2.32 g/cm3 from physics.nist.gov/cgi-bin/Star/compos.pl?matno=176.
# MatWeb Material Property Data www.matweb.com lists density = 2.32 g/cm3 and formula.
# There is a significant variation in densities listed for different types of gypsum.  For example, density = 1.12 to 2.79 at www.simetric.co.uk/si_materials.htm.
# Gypsum is the primary component of wallboard or drywall.  Density of wallboard = 43 lb/ft3 = 0.69 g/cm3 in Table 35-1, Engineering Materials Handbook, C.L. Mantell, 1958.
# Density = 0.75 g/cm3 in Table 7.5 of Radiation Shielding by J.K. Shultis and R.E. Faw, Prentise-Hall, 1996.

from elsa import EMaterial

m162 = EMaterial(name="Gypsum (Plaster of Paris)", color=(159, 152, 103))
m162.set_density("g/cm3", 2.320000)
m162.add_nuclide("H1", 3.332950e-01)
m162.add_nuclide("H2", 3.833333e-05)
m162.add_nuclide("O16", 4.987850e-01)
m162.add_nuclide("O17", 1.900000e-04)
m162.add_nuclide("O18", 1.025000e-03)
m162.add_nuclide("S32", 7.915833e-02)
m162.add_nuclide("S33", 6.250000e-04)
m162.add_nuclide("S34", 3.541667e-03)
m162.add_nuclide("S36", 8.333333e-06)
m162.add_nuclide("Ca40", 8.078417e-02)
m162.add_nuclide("Ca42", 5.391667e-04)
m162.add_nuclide("Ca43", 1.125000e-04)
m162.add_nuclide("Ca44", 1.738333e-03)
m162.add_nuclide("Ca46", 3.333333e-06)
m162.add_nuclide("Ca48", 1.558333e-04)
