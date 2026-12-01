# 118 - Ethyl Acetate
# Formula and density = 0.901 g/cm3 at 20C from http://www.matweb.com/search/DataSheet.aspx?MatGUID=c634566b56e04467bbfc09ffd3434ebb&ckck=1.

from elsa import EMaterial

m118 = EMaterial(name="Ethyl Acetate", color=(221, 146, 253))
m118.set_density("g/cm3", 0.901000)
m118.add_nuclide("H1", 5.713633e-01)
m118.add_nuclide("H2", 6.571434e-05)
m118.add_nuclide("C12", 2.826569e-01)
m118.add_nuclide("C13", 3.057140e-03)
m118.add_nuclide("O16", 1.425099e-01)
m118.add_nuclide("O17", 5.428566e-05)
m118.add_nuclide("O18", 2.928569e-04)
