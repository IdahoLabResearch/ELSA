# 322 - Sodium Nitrate
# Theoretical density = 2.261 g/cm3 from physics.nist.gov/cgi-bin/Star/compos.pl?matno=254.  Bulk density = 1.35 g/cm3 at www.powderhandling.com.au/bulk-density-chart/.
# Formula from CRC Handbook of Chemistry and Physics, 89th ed., p.4-90.
# MatWeb.com and AmericanElements.com list density of 2.26 g/cm3.
# NIH PubChem lists density of 2.26 and 2.3 g/cm3.
# WebMineral.com lists NaNO3 as nitratine with a density range of 2.24 - 2.29 g/cm3 with an average of 2.26 g/cm3.

from elsa import EMaterial

m322 = EMaterial(name="Sodium Nitrate", color=(245, 175, 4))
m322.set_density("g/cm3", 2.261000)
m322.add_nuclide("N14", 1.992720e-01)
m322.add_nuclide("N15", 7.280000e-04)
m322.add_nuclide("O16", 5.985420e-01)
m322.add_nuclide("O17", 2.280000e-04)
m322.add_nuclide("O18", 1.230000e-03)
m322.add_nuclide("Na23", 2.000000e-01)
