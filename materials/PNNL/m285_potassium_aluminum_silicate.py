# 285 - Potassium Aluminum Silicate
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-82.  This reference lists the density = 2.56 g/cm3.
# The mineral form of this compound is called microcline.  The density for this mineral = 2.56 g/cm3 at webmineral.com/data/Microcline.shtml.
# The density = 1.1 g/cm3 was chosen based on the maximum value for the density for clumping cat litter.  See cat litter (clumping).

from elsa import EMaterial

m285 = EMaterial(name="Potassium Aluminum Silicate", color=(239, 131, 112))
m285.set_density("g/cm3", 1.100000)
m285.add_nuclide("O16", 6.138892e-01)
m285.add_nuclide("O17", 2.338462e-04)
m285.add_nuclide("O18", 1.261538e-03)
m285.add_nuclide("Al27", 7.692308e-02)
m285.add_nuclide("Si28", 2.128223e-01)
m285.add_nuclide("Si29", 1.081154e-02)
m285.add_nuclide("Si30", 7.135385e-03)
m285.add_nuclide("K39", 7.173700e-02)
m285.add_nuclide("K40", 9.000000e-06)
m285.add_nuclide("K41", 5.177077e-03)
