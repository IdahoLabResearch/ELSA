# 58 - Cadmium Tungstate (CWO)
# Density = 7.9 g/cm3 and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=128.
# Formula and same density on page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# http://www.matweb.com/search/datasheet.aspx?matguid=7a2e1c6f9256490c8d1f175d306a4265

from elsa import EMaterial

m58 = EMaterial(name="Cadmium Tungstate (CWO)", color=(60, 5, 160))
m58.set_density("g/cm3", 7.900000)
m58.add_nuclide("O16", 6.650467e-01)
m58.add_nuclide("O17", 2.533333e-04)
m58.add_nuclide("O18", 1.366667e-03)
m58.add_nuclide("Cd106", 2.083333e-03)
m58.add_nuclide("Cd108", 1.483333e-03)
m58.add_nuclide("Cd110", 2.081667e-02)
m58.add_nuclide("Cd111", 2.133333e-02)
m58.add_nuclide("Cd112", 4.021667e-02)
m58.add_nuclide("Cd113", 2.036667e-02)
m58.add_nuclide("Cd114", 4.788333e-02)
m58.add_nuclide("Cd116", 1.248333e-02)
m58.add_nuclide("W180", 2.000000e-04)
m58.add_nuclide("W182", 4.416667e-02)
m58.add_nuclide("W183", 2.385000e-02)
m58.add_nuclide("W184", 5.106667e-02)
m58.add_nuclide("W186", 4.738333e-02)
