# 389 - Vermiculite, Exfoliated
# Bulk density of medium size (2 to 8 mm) vermiculite is about 0.085 g/cm3 from http://www.schundler.com/techverm.htm
# The density is lower for larger pieces and higher for smaller pieces.
# The composition is calculated based on http://www.schundler.com/techverm.htm
# Density from 0.064 to 0.160 from http://www.vermiculite.org/properties.htm and http://www.vermiculite.net/.

from elsa import EMaterial

m389 = EMaterial(name="Vermiculite, Exfoliated", color=(38, 179, 189))
m389.set_density("g/cm3", 0.085000)
m389.add_nuclide("H1", 1.971511e-01)
m389.add_nuclide("H2", 2.267498e-05)
m389.add_nuclide("O16", 5.197130e-01)
m389.add_nuclide("O17", 1.979720e-04)
m389.add_nuclide("O18", 1.068007e-03)
m389.add_nuclide("Mg24", 7.279451e-02)
m389.add_nuclide("Mg25", 9.215662e-03)
m389.add_nuclide("Mg26", 1.014644e-02)
m389.add_nuclide("Al27", 3.930467e-02)
m389.add_nuclide("Si28", 1.045898e-01)
m389.add_nuclide("Si29", 5.313245e-03)
m389.add_nuclide("Si30", 3.506628e-03)
m389.add_nuclide("K39", 8.679169e-03)
m389.add_nuclide("K40", 1.088873e-06)
m389.add_nuclide("K41", 6.263535e-04)
m389.add_nuclide("Ca40", 6.642469e-03)
m389.add_nuclide("Ca42", 4.433292e-05)
m389.add_nuclide("Ca43", 9.250299e-06)
m389.add_nuclide("Ca44", 1.429343e-04)
m389.add_nuclide("Ca46", 2.740829e-07)
m389.add_nuclide("Ca48", 1.281338e-05)
m389.add_nuclide("Ti46", 2.852075e-04)
m389.add_nuclide("Ti47", 2.572053e-04)
m389.add_nuclide("Ti48", 2.548545e-03)
m389.add_nuclide("Ti49", 1.870270e-04)
m389.add_nuclide("Ti50", 1.790757e-04)
m389.add_nuclide("Fe54", 1.014723e-03)
m389.add_nuclide("Fe56", 1.592898e-02)
m389.add_nuclide("Fe57", 3.678696e-04)
m389.add_nuclide("Fe58", 4.895669e-05)
