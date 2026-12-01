# 177 - Iron, Wrought (Byers No.1)
# Weight fractions from Table 51.40, and density from Table 51.41 of Reactor Handbook, 2nd edition, Vol. 1, Materials, edited by C. R. Tipton, 1960.  Table 51.40 lists 1.2 wt.% as slag.  This was omitted since it is not specified what elements are in slag.  The weight fractions in the table were then divided by 0.988 so that the weight fractions would sum to unity.

from elsa import EMaterial

m177 = EMaterial(name="Iron, Wrought (Byers No.1)", color=(92, 142, 142))
m177.set_density("g/cm3", 7.700000)
m177.add_nuclide("C12", 3.706939e-03)
m177.add_nuclide("C13", 4.009324e-05)
m177.add_nuclide("Si28", 2.917295e-03)
m177.add_nuclide("Si29", 1.482009e-04)
m177.add_nuclide("Si30", 9.780940e-05)
m177.add_nuclide("P31", 1.126504e-03)
m177.add_nuclide("S32", 1.662269e-04)
m177.add_nuclide("S33", 1.312456e-06)
m177.add_nuclide("S34", 7.437248e-06)
m177.add_nuclide("S36", 1.749941e-08)
m177.add_nuclide("Mn55", 1.537225e-04)
m177.add_nuclide("Fe54", 5.796103e-02)
m177.add_nuclide("Fe56", 9.098643e-01)
m177.add_nuclide("Fe57", 2.101273e-02)
m177.add_nuclide("Fe58", 2.796409e-03)
