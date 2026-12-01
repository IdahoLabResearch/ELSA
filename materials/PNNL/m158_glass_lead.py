# 158 - Glass, Lead
# Density and weight fractions from physics.nist.gov/cgi-bin/Star/compos.pl?matno=170.

from elsa import EMaterial

m158 = EMaterial(name="Glass, Lead", color=(2, 209, 13))
m158.set_density("g/cm3", 6.220000)
m158.add_nuclide("O16", 5.915122e-01)
m158.add_nuclide("O17", 2.253222e-04)
m158.add_nuclide("O18", 1.215554e-03)
m158.add_nuclide("Si28", 1.610167e-01)
m158.add_nuclide("Si29", 8.179773e-03)
m158.add_nuclide("Si30", 5.398475e-03)
m158.add_nuclide("Ti46", 8.456949e-04)
m158.add_nuclide("Ti47", 7.626631e-04)
m158.add_nuclide("Ti48", 7.556925e-03)
m158.add_nuclide("Ti49", 5.545709e-04)
m158.add_nuclide("Ti50", 5.309939e-04)
m158.add_nuclide("As75", 2.145571e-03)
m158.add_nuclide("Pb204", 3.080778e-03)
m158.add_nuclide("Pb206", 5.303340e-02)
m158.add_nuclide("Pb207", 4.863228e-02)
m158.add_nuclide("Pb208", 1.153091e-01)
