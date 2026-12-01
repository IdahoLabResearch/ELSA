# 33 - Bone Equivalent Plastic, B-110
# Density and weight fractions in J. J. Spokas and D. R. White, A Conducting Plastic Simulating Cortical Bone at https://iopscience.iop.org/article/10.1088/0031-9155/27/1/012/pdf; with the carbon fraction adjusted from 0.3672 to 0.3673 to provide normalization to 1

from elsa import EMaterial

m33 = EMaterial(name="Bone Equivalent Plastic, B-110", color=(165, 141, 133))
m33.set_density("g/cm3", 1.785000)
m33.add_nuclide("H1", 3.863505e-01)
m33.add_nuclide("H2", 4.443542e-05)
m33.add_nuclide("C12", 3.319228e-01)
m33.add_nuclide("C13", 3.589987e-03)
m33.add_nuclide("N14", 3.098268e-02)
m33.add_nuclide("N15", 1.131890e-04)
m33.add_nuclide("O16", 3.098780e-02)
m33.add_nuclide("O17", 1.180405e-05)
m33.add_nuclide("O18", 6.367974e-05)
m33.add_nuclide("F19", 1.439654e-01)
m33.add_nuclide("Ca40", 6.976618e-02)
m33.add_nuclide("Ca42", 4.656308e-04)
m33.add_nuclide("Ca43", 9.715635e-05)
m33.add_nuclide("Ca44", 1.501246e-03)
m33.add_nuclide("Ca46", 2.878707e-06)
m33.add_nuclide("Ca48", 1.345795e-04)
