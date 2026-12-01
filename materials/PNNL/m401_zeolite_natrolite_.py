# 401 - Zeolite (Natrolite)
# Formula and density from http://www.webmineral.com
# Non-clumping cat litter is often made of zeolite, diatomaceous earth, and/or sepiolite.  The formula is for natrolite (http://www.galleries.com/Minerals/By_Name.htm) which is one form of the mineral group called zeolite (http://en.wikipedia.org/wiki/Zeolite).

from elsa import EMaterial

m401 = EMaterial(name="Zeolite (Natrolite)", color=(22, 117, 85))
m401.set_density("g/cm3", 2.250000)
m401.add_nuclide("H1", 1.738930e-01)
m401.add_nuclide("H2", 2.000000e-05)
m401.add_nuclide("O16", 5.204713e-01)
m401.add_nuclide("O17", 1.982609e-04)
m401.add_nuclide("O18", 1.069565e-03)
m401.add_nuclide("Na23", 8.695652e-02)
m401.add_nuclide("Al27", 8.695652e-02)
m401.add_nuclide("Si28", 1.202909e-01)
m401.add_nuclide("Si29", 6.110870e-03)
m401.add_nuclide("Si30", 4.033043e-03)
