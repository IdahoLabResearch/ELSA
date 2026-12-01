# 310 - Silciate Yttrium - 0.5 atom% Cerium
#  Formula is Y3Al5O12(Ce) but the formula isn't used in the calculation due to the Ce dopant
#  Material properties taken from https://www.epic-crystal.com/oxide-scintillators/yso-ce-scintillator.html
#  Dopant (aka Activator) added at 0.5 atom percent

from elsa import EMaterial

m310 = EMaterial(name="Silciate Yttrium - 0.5 atom% Cerium", color=(244, 110, 148))
m310.set_density("g/cm3", 4.500000)
m310.add_nuclide("Y89", 1.421734e-01)
m310.add_nuclide("S32", 2.035938e-01)
m310.add_nuclide("S33", 1.607489e-03)
m310.add_nuclide("S34", 9.109104e-03)
m310.add_nuclide("S36", 2.143319e-05)
m310.add_nuclide("O16", 6.414321e-01)
m310.add_nuclide("O17", 2.443379e-04)
m310.add_nuclide("O18", 1.318139e-03)
m310.add_nuclide("Ce136", 9.251980e-07)
m310.add_nuclide("Ce138", 1.255269e-06)
m310.add_nuclide("Ce140", 4.423447e-04)
m310.add_nuclide("Ce142", 5.558189e-05)
