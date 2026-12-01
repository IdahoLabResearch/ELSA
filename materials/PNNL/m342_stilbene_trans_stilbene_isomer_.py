# 342 - Stilbene (trans-stilbene isomer)
# Density and formula from https://pubchem.ncbi.nlm.nih.gov/compound/trans-Stilbene

from elsa import EMaterial

m342 = EMaterial(name="Stilbene (trans-stilbene isomer)", color=(183, 60, 53))
m342.set_density("g/cm3", 0.970700)
m342.add_nuclide("H1", 4.614854e-01)
m342.add_nuclide("H2", 5.307692e-05)
m342.add_nuclide("C12", 5.327000e-01)
m342.add_nuclide("C13", 5.761538e-03)
