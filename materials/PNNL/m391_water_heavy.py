# 391 - Water, Heavy
# Formula and density from NIH PubChempubchem.ncbi.nlm.nih.gov
# Density also from O'Neil, M.J. (ed.). The Merck Index - An Encyclopedia of Chemicals, Drugs, and Biologicals. Cambridge, UK: Royal Society of Chemistry, 2013., p. 532

from elsa import EMaterial

m391 = EMaterial(name="Water, Heavy", color=(40, 40, 252))
m391.set_density("g/cm3", 1.104400)
m391.add_nuclide("H2", 6.666667e-01)
m391.add_nuclide("O16", 3.325233e-01)
m391.add_nuclide("O17", 1.266667e-04)
m391.add_nuclide("O18", 6.833333e-04)
