# 365 - Titanium alloy, grade 5
# Active Standard ASTM B348/B348M - 19: Standard Specification for Titanium and Titanium Alloy Bars and Billets
# TABLE 1 Chemical Requirements. Grade 5, UNS Number R56400
# Density obtained from http://www.matweb.com/search/DataSheet.aspx?MatGUID=b350a789eda946c6b86a3e4d3c577b39

from elsa import EMaterial

m365 = EMaterial(name="Titanium alloy, grade 5", color=(86, 2, 176))
m365.set_density("g/cm3", 4.430000)
m365.add_nuclide("C12", 2.978529e-03)
m365.add_nuclide("C13", 3.221496e-05)
m365.add_nuclide("O16", 5.636613e-03)
m365.add_nuclide("O17", 2.147131e-06)
m365.add_nuclide("O18", 1.158320e-05)
m365.add_nuclide("N14", 1.607660e-03)
m365.add_nuclide("N15", 5.873261e-06)
m365.add_nuclide("H1", 6.725740e-03)
m365.add_nuclide("H2", 7.735491e-07)
m365.add_nuclide("Fe54", 1.892382e-04)
m365.add_nuclide("Fe56", 2.970635e-03)
m365.add_nuclide("Fe57", 6.860491e-05)
m365.add_nuclide("Fe58", 9.130054e-06)
m365.add_nuclide("Al27", 1.026096e-01)
m365.add_nuclide("V50", 8.873130e-05)
m365.add_nuclide("V51", 3.540379e-02)
m365.add_nuclide("Ti46", 6.943688e-02)
m365.add_nuclide("Ti47", 6.261944e-02)
m365.add_nuclide("Ti48", 6.204711e-01)
m365.add_nuclide("Ti49", 4.553376e-02)
m365.add_nuclide("Ti50", 4.359794e-02)
