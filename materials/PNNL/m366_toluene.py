# 366 - Toluene
# Density from https://physics.nist.gov/cgi-bin/Star/compos.pl?matno=266
# Formula from https://pubchem.ncbi.nlm.nih.gov/compound/Toluene

from elsa import EMaterial

m366 = EMaterial(name="Toluene", color=(235, 54, 86))
m366.set_density("g/cm3", 0.866900)
m366.add_nuclide("H1", 5.332720e-01)
m366.add_nuclide("H2", 6.133333e-05)
m366.add_nuclide("C12", 4.616733e-01)
m366.add_nuclide("C13", 4.993333e-03)
