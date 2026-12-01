# 293 - Rayon
# Wikiopedia (rayon) says 'Rayon is a manufactured fiber made from regenerated cellulose fiber.'
# MatWeb.com lists densities of 1.14-1.19 g/cm3 for resins and 1.52 for cloth fiber.

from elsa import EMaterial

m293 = EMaterial(name="Rayon", color=(253, 178, 8))
m293.set_density("g/cm3", 1.160000)
m293.add_nuclide("H1", 4.761357e-01)
m293.add_nuclide("H2", 5.476190e-05)
m293.add_nuclide("C12", 2.826571e-01)
m293.add_nuclide("C13", 3.057143e-03)
m293.add_nuclide("O16", 2.375167e-01)
m293.add_nuclide("O17", 9.047619e-05)
m293.add_nuclide("O18", 4.880952e-04)
