# 232 - Nylon, Type 6 and Type 6/6
# Density from physics.nist.gov/cgi-bin/Star/compos.pl?matno=209.
# Formula from page 138 of  LA-UR-09-0380, Criticality Calculations with MCNP5: A Primer by R. Brewer, LANL, Jan 2009.
# This nylon is an example of a polyamide, which is sometimes abbreviated PI, and has the formula (C6H11ON)n on page II.F.1-6 of ARH-600 (ncsp.llnl.gov/docs/ARH600_Vol_I.pdf).
# en.wikipedia.org/wiki/Nylon shows 'Nylon 6' as NH−(CH2)5−CO.
# en.wikipedia.org/wiki/Nylon_11 lists a density range of Nylon 6 as 1.13-1.16 g/cm3.

from elsa import EMaterial

m232 = EMaterial(name="Nylon, Type 6 and Type 6/6", color=(126, 123, 196))
m232.set_density("g/cm3", 1.140000)
m232.add_nuclide("H1", 5.788808e-01)
m232.add_nuclide("H2", 6.657895e-05)
m232.add_nuclide("C12", 3.124105e-01)
m232.add_nuclide("C13", 3.378947e-03)
m232.add_nuclide("N14", 5.244000e-02)
m232.add_nuclide("N15", 1.915789e-04)
m232.add_nuclide("O16", 5.250368e-02)
m232.add_nuclide("O17", 2.000000e-05)
m232.add_nuclide("O18", 1.078947e-04)
