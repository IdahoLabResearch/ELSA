# 53 - CELOTEX (Lignocellulosic Fiberboard)
# Celotex, which is a registered brand name, refers to a lignocellulosic fiberboard made by Celotex corp.
# Density is about 15 lb/ft3 = 0.24 g/cm3 from Table 4 of http://sti.srs.gov/fulltext/tr2000444/tr2000444.html.
# The density range can be 0.18 up to 0.31 g/cm3 (page 134 of  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009).  This reference uses cellulose (C6H10O5) as the formula of celotex.

from elsa import EMaterial

m53 = EMaterial(name="CELOTEX (Lignocellulosic Fiberboard)", color=(222, 29, 244))
m53.set_density("g/cm3", 0.250000)
m53.add_nuclide("C12", 2.826571e-01)
m53.add_nuclide("C13", 3.057143e-03)
m53.add_nuclide("H1", 4.761357e-01)
m53.add_nuclide("H2", 5.476190e-05)
m53.add_nuclide("O16", 2.375167e-01)
m53.add_nuclide("O17", 9.047619e-05)
m53.add_nuclide("O18", 4.880952e-04)
