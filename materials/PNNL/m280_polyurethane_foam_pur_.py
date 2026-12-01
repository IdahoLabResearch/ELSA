# 280 - Polyurethane Foam (PUR)
# Abbreviated PUR or PU (en.wikipedia.org/wiki/Polyurethane).
# Density = 0.021 g/cm3 and wt. fractions from  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# Density = 0.00800 to 4.50 g/cm3 for unreinforced polyurethane foam at www.matweb.com/search/DataSheet.aspx?MatGUID=91d44cae736e4b36bcba94720654eeae.

from elsa import EMaterial

m280 = EMaterial(name="Polyurethane Foam (PUR)", color=(116, 216, 33))
m280.set_density("g/cm3", 0.021000)
m280.add_nuclide("H1", 3.599820e-01)
m280.add_nuclide("H2", 4.140269e-05)
m280.add_nuclide("C12", 3.965890e-01)
m280.add_nuclide("C13", 4.289399e-03)
m280.add_nuclide("N14", 7.618077e-02)
m280.add_nuclide("N15", 2.783110e-04)
m280.add_nuclide("O16", 1.622439e-01)
m280.add_nuclide("O17", 6.180288e-05)
m280.add_nuclide("O18", 3.334103e-04)
