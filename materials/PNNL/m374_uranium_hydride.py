# 374 - Uranium Hydride
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov
# Density from American Elements: www.americanelements.com

from elsa import EMaterial

m374 = EMaterial(name="Uranium Hydride", color=(219, 6, 6))
m374.set_density("g/cm3", 11.100000)
m374.add_nuclide("H1", 7.499138e-01)
m374.add_nuclide("H2", 8.625000e-05)
m374.add_nuclide("U234", 6.786720e-05)
m374.add_nuclide("U235", 7.592988e-03)
m374.add_nuclide("U236", 3.477953e-05)
m374.add_nuclide("U238", 2.423044e-01)
