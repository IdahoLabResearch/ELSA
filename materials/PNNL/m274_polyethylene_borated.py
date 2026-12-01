# 274 - Polyethylene, Borated
# 10.0 wt% B as B4C in polyethylene.
# Many manufactures produce 5 wt% with a density range from 0.92 to 1.07 g/cm3.  Some manufactures make borated polyethylene ranging from 1% to 30% boron by weight. .

from elsa import EMaterial

m274 = EMaterial(name="Polyethylene, Borated", color=(8, 105, 218))
m274.set_density("g/cm3", 1.000000)
m274.add_nuclide("H1", 6.276834e-01)
m274.add_nuclide("H2", 7.219189e-05)
m274.add_nuclide("B10", 9.289353e-03)
m274.add_nuclide("B11", 3.739081e-02)
m274.add_nuclide("C12", 3.220807e-01)
m274.add_nuclide("C13", 3.483537e-03)
