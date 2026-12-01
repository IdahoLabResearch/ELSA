# 4 - Air (dry, near sea level)
# Density and weight fractions from http://physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html.

from elsa import EMaterial

m4 = EMaterial(name="Air (dry, near sea level)", color=(40, 255, 255))
m4.set_density("g/cm3", 0.001205)
m4.add_nuclide("C12", 1.485861e-04)
m4.add_nuclide("C13", 1.607067e-06)
m4.add_nuclide("N14", 7.815735e-01)
m4.add_nuclide("N15", 2.855321e-03)
m4.add_nuclide("O16", 2.102377e-01)
m4.add_nuclide("O17", 8.008494e-05)
m4.add_nuclide("O18", 4.320372e-04)
m4.add_nuclide("Ar36", 1.558293e-05)
m4.add_nuclide("Ar38", 2.938149e-06)
m4.add_nuclide("Ar40", 4.652622e-03)
