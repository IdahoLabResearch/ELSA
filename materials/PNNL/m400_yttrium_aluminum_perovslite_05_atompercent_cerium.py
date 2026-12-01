# 400 - Yttrium Aluminum Perovslite - 0.5 atom% Cerium
#  Formula is YOAl3(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Material properties taken from https://www.epic-crystal.com/oxide-scintillators/yap-ce-scintillator.html
#  Dopant (aka Activator) added at 0.5 atom percent

from elsa import EMaterial

m400 = EMaterial(
    name="Yttrium Aluminum Perovslite - 0.5 atom% Cerium", color=(207, 18, 93)
)
m400.set_density("g/cm3", 5.400000)
m400.add_nuclide("Y89", 1.990000e-01)
m400.add_nuclide("Al27", 5.970000e-01)
m400.add_nuclide("O16", 1.985164e-01)
m400.add_nuclide("O17", 7.562000e-05)
m400.add_nuclide("O18", 4.079500e-04)
m400.add_nuclide("Ce136", 9.250000e-06)
m400.add_nuclide("Ce138", 1.255000e-05)
m400.add_nuclide("Ce140", 4.422500e-03)
m400.add_nuclide("Ce142", 5.557000e-04)
