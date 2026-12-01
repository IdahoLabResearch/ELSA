# 29 - Bismuth Germanate (BGO)
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=117, where
# it is called Bismuth Germanium Oxide.
# Same density given on page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# Same density and formula at http://www.matweb.com/search/DataSheet.aspx?MatGUID=2d1d6d96969a448f8806b19c12e37d5a

from elsa import EMaterial

m29 = EMaterial(name="Bismuth Germanate (BGO)", color=(64, 255, 0))
m29.set_density("g/cm3", 7.130000)
m29.add_nuclide("O16", 6.300442e-01)
m29.add_nuclide("O17", 2.400000e-04)
m29.add_nuclide("O18", 1.294737e-03)
m29.add_nuclide("Ge70", 3.247895e-02)
m29.add_nuclide("Ge72", 4.334211e-02)
m29.add_nuclide("Ge73", 1.223684e-02)
m29.add_nuclide("Ge74", 5.763158e-02)
m29.add_nuclide("Ge76", 1.220526e-02)
m29.add_nuclide("Bi209", 2.105263e-01)
