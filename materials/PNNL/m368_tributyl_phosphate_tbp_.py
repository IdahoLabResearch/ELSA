# 368 - Tributyl Phosphate (TBP)
# Density and formula from https://pubchem.ncbi.nlm.nih.gov/source/hsdb/1678

from elsa import EMaterial

m368 = EMaterial(name="Tributyl Phosphate (TBP)", color=(182, 122, 216))
m368.set_density("g/cm3", 0.978000)
m368.add_nuclide("H1", 6.135658e-01)
m368.add_nuclide("H2", 7.056818e-05)
m368.add_nuclide("C12", 2.698091e-01)
m368.add_nuclide("C13", 2.918182e-03)
m368.add_nuclide("O16", 9.068818e-02)
m368.add_nuclide("O17", 3.454545e-05)
m368.add_nuclide("O18", 1.863636e-04)
m368.add_nuclide("P31", 2.272727e-02)
