# 145 - Gadolinium Aluminum Galium Oxide - 0.5 atom% Cerium doped
#  Formula is Gd3Al2Ga3O12(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Material properties taken from https://www.epic-crystal.com/oxide-scintillators/gagg-ce-scintillator.html
#  Dopant (aka Activator) added at 0.5 atom percent

from elsa import EMaterial

m145 = EMaterial(
    name="Gadolinium Aluminum Galium Oxide - 0.5 atom% Cerium doped", color=(140, 80, 4)
)
m145.set_density("g/cm3", 6.600000)
m145.add_nuclide("Gd152", 2.985000e-04)
m145.add_nuclide("Gd154", 3.253650e-03)
m145.add_nuclide("Gd155", 2.208900e-02)
m145.add_nuclide("Gd156", 3.055147e-02)
m145.add_nuclide("Gd157", 2.335762e-02)
m145.add_nuclide("Gd158", 3.707370e-02)
m145.add_nuclide("Gd160", 3.262605e-02)
m145.add_nuclide("Al27", 9.950000e-02)
m145.add_nuclide("Ga69", 8.971119e-02)
m145.add_nuclide("Ga71", 5.953881e-02)
m145.add_nuclide("O16", 5.955493e-01)
m145.add_nuclide("O17", 2.268600e-04)
m145.add_nuclide("O18", 1.223850e-03)
m145.add_nuclide("Ce136", 9.250000e-06)
m145.add_nuclide("Ce138", 1.255000e-05)
m145.add_nuclide("Ce140", 4.422500e-03)
m145.add_nuclide("Ce142", 5.557000e-04)
