# 111 - Concrete, Serpentine
# Density = 2.1 g/cm3, and weight fractions calculated from partial densities (g/cm3) for each element, from
# Table 8.8 of Radiation Shielding by J.K. Shultis and R.E. Faw, Prentise-Hall, 1996.
# Data is from ANSI/ANS-6.4-1985.
# Density = 2.13 g/cm3 and a similar composition in Tables 9.1.12-33 and 34 of Engineering Compendium on Radiation Shielding edited by R.G. Jaeger, et al, Vol.2, Shielding Materials, Springer-Verlag, 1975.

from elsa import EMaterial

m111 = EMaterial(name="Concrete, Serpentine", color=(64, 132, 64))
m111.set_density("g/cm3", 2.100000)
m111.add_nuclide("H1", 2.461664e-01)
m111.add_nuclide("H2", 2.831240e-05)
m111.add_nuclide("C12", 1.168362e-03)
m111.add_nuclide("C13", 1.263669e-05)
m111.add_nuclide("O16", 4.977640e-01)
m111.add_nuclide("O17", 1.896111e-04)
m111.add_nuclide("O18", 1.022902e-03)
m111.add_nuclide("Na23", 2.775997e-03)
m111.add_nuclide("Mg24", 6.843529e-02)
m111.add_nuclide("Mg25", 8.663791e-03)
m111.add_nuclide("Mg26", 9.538834e-03)
m111.add_nuclide("Al27", 1.103599e-02)
m111.add_nuclide("Si28", 1.070929e-01)
m111.add_nuclide("Si29", 5.440404e-03)
m111.add_nuclide("Si30", 3.590550e-03)
m111.add_nuclide("K39", 1.521971e-03)
m111.add_nuclide("K40", 1.909438e-07)
m111.add_nuclide("K41", 1.098368e-04)
m111.add_nuclide("Ca40", 2.572424e-02)
m111.add_nuclide("Ca42", 1.716877e-04)
m111.add_nuclide("Ca43", 3.582356e-05)
m111.add_nuclide("Ca44", 5.535404e-04)
m111.add_nuclide("Ca46", 1.061439e-06)
m111.add_nuclide("Ca48", 4.962227e-05)
m111.add_nuclide("Cr50", 1.186184e-05)
m111.add_nuclide("Cr52", 2.287437e-04)
m111.add_nuclide("Cr53", 2.593770e-05)
m111.add_nuclide("Cr54", 6.456444e-06)
m111.add_nuclide("Fe54", 5.045983e-04)
m111.add_nuclide("Fe56", 7.921115e-03)
m111.add_nuclide("Fe57", 1.829331e-04)
m111.add_nuclide("Fe58", 2.434504e-05)
