# 361 - Tissue, Testis (ICRU)
# http://physics.nist.gov/PhysRefData/XrayMassCoef/tab2.html
# Based on the International Commission on Radiation Units and Measurements (ICRU-44).

from elsa import EMaterial

m361 = EMaterial(name="Tissue, Testis (ICRU)", color=(246, 164, 164))
m361.set_density("g/cm3", 1.040000)
m361.add_nuclide("H1", 6.450955e-01)
m361.add_nuclide("H2", 7.419452e-05)
m361.add_nuclide("C12", 5.002837e-02)
m361.add_nuclide("C13", 5.410933e-04)
m361.add_nuclide("N14", 8.728177e-03)
m361.add_nuclide("N15", 3.188663e-05)
m361.add_nuclide("O16", 2.930126e-01)
m361.add_nuclide("O17", 1.116160e-04)
m361.add_nuclide("O18", 6.021391e-04)
m361.add_nuclide("Na23", 5.337197e-04)
m361.add_nuclide("P31", 1.980724e-04)
m361.add_nuclide("S32", 3.634634e-04)
m361.add_nuclide("S33", 2.869750e-06)
m361.add_nuclide("S34", 1.626192e-05)
m361.add_nuclide("S36", 3.826333e-08)
m361.add_nuclide("Cl35", 2.622124e-04)
m361.add_nuclide("Cl37", 8.389689e-05)
m361.add_nuclide("K39", 2.926689e-04)
m361.add_nuclide("K40", 3.671773e-08)
m361.add_nuclide("K41", 2.112117e-05)
