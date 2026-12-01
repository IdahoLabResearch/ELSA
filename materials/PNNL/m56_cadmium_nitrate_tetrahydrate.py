# 56 - Cadmium Nitrate Tetrahydrate
# Density and formula from http://www.matweb.com/search/DataSheet.aspx?MatGUID=80e249115072405
# 5982967256325061f.

from elsa import EMaterial

m56 = EMaterial(name="Cadmium Nitrate Tetrahydrate", color=(55, 2, 155))
m56.set_density("g/cm3", 2.450000)
m56.add_nuclide("H1", 3.809086e-01)
m56.add_nuclide("H2", 4.380952e-05)
m56.add_nuclide("N14", 9.489143e-02)
m56.add_nuclide("N15", 3.466667e-04)
m56.add_nuclide("O16", 4.750333e-01)
m56.add_nuclide("O17", 1.809524e-04)
m56.add_nuclide("O18", 9.761905e-04)
m56.add_nuclide("Cd106", 5.952381e-04)
m56.add_nuclide("Cd108", 4.238095e-04)
m56.add_nuclide("Cd110", 5.947619e-03)
m56.add_nuclide("Cd111", 6.095238e-03)
m56.add_nuclide("Cd112", 1.149048e-02)
m56.add_nuclide("Cd113", 5.819048e-03)
m56.add_nuclide("Cd114", 1.368095e-02)
m56.add_nuclide("Cd116", 3.566667e-03)
