# 126 - Explosive compound, NG
# Nitroglycerin, Trinitroglycerol, Glycerol Trinitrate, etc. from http://en.wikipedia.org/wiki/Nitroglycerin.
# Abbreviation and formula from p.8 of Modern Methods and Applications in Analysis of Explosives, Jehuda Yinon and Shmuel Zitrin, John Wiley & Sons, Inc., New York, 1993.
# Density = 1.6 g/cm3 from Knovel Critial Tables, 2nd edition, 2008.

from elsa import EMaterial

m126 = EMaterial(name="Explosive compound, NG", color=(162, 6, 4))
m126.set_density("g/cm3", 1.600000)
m126.add_nuclide("H1", 2.499713e-01)
m126.add_nuclide("H2", 2.875000e-05)
m126.add_nuclide("C12", 1.483950e-01)
m126.add_nuclide("C13", 1.605000e-03)
m126.add_nuclide("N14", 1.494540e-01)
m126.add_nuclide("N15", 5.460000e-04)
m126.add_nuclide("O16", 4.489065e-01)
m126.add_nuclide("O17", 1.710000e-04)
m126.add_nuclide("O18", 9.225000e-04)
