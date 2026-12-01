# 57 - Cadmium Telluride
# Density and weight fractions from http://physics.nist.gov/cgi-bin/Star/compos.pl?matno=127.
# Formula from CRC Handbook of Chemistry and Physics, 89th edition, page 4-54
# http://www.matweb.com/search/DataSheet.aspx?MatGUID=3f3bbec8a6664fc3963fe8d79adc2622, matweb lists density as 5.86

from elsa import EMaterial

m57 = EMaterial(name="Cadmium Telluride", color=(60, 0, 160))
m57.set_density("g/cm3", 6.200000)
m57.add_nuclide("Cd106", 6.250000e-03)
m57.add_nuclide("Cd108", 4.450000e-03)
m57.add_nuclide("Cd110", 6.245000e-02)
m57.add_nuclide("Cd111", 6.400000e-02)
m57.add_nuclide("Cd112", 1.206500e-01)
m57.add_nuclide("Cd113", 6.110000e-02)
m57.add_nuclide("Cd114", 1.436500e-01)
m57.add_nuclide("Cd116", 3.745000e-02)
m57.add_nuclide("Te120", 4.500000e-04)
m57.add_nuclide("Te122", 1.275000e-02)
m57.add_nuclide("Te123", 4.450000e-03)
m57.add_nuclide("Te124", 2.370000e-02)
m57.add_nuclide("Te125", 3.535000e-02)
m57.add_nuclide("Te126", 9.420000e-02)
m57.add_nuclide("Te128", 1.587000e-01)
m57.add_nuclide("Te130", 1.704000e-01)
