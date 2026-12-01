# 235 - Oil, Crude (Heavy, Mexican)
# Density and weight fractions from Table 7.1.8 of Mark's Standard Handbook for Mechanical Engineers, 10th edition, 1966.
# Other types of fuel oil are in Table 51.99 of Reactor Handbook, 2nd ed, Vol. 1, Materials, C.R. Tipton, 1960.

from elsa import EMaterial

m235 = EMaterial(name="Oil, Crude (Heavy, Mexican)", color=(9, 121, 238))
m235.set_density("g/cm3", 0.975000)
m235.add_nuclide("H1", 5.876740e-01)
m235.add_nuclide("H2", 6.759029e-05)
m235.add_nuclide("C12", 4.004289e-01)
m235.add_nuclide("C13", 4.330930e-03)
m235.add_nuclide("S32", 7.122843e-03)
m235.add_nuclide("S33", 5.623889e-05)
m235.add_nuclide("S34", 3.186870e-04)
m235.add_nuclide("S36", 7.498518e-07)
