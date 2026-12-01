# 309 - Sepiolite
# Formula from webmineral.com/data/Sepiolite.shtml, and rpd.oxfordjournals.org/cgi/content/full/131/3/390.
# Density = 2.14 and 2.18 g/cm3 at webmineral.com/data/Sepiolite.shtml.
# Density = 2.08 g/cm3 at www.minersoc.org/pages/Archive-CM/Volume_34/34-4-647.pdf.
# NIH PubChem says 'sepiolite' refers to H4Mg2O10Si3 and H8Mg2O10Si3.
# AmericanElements.com says 'sepiolite' is Mg2H2(SiO3)3nH2O

from elsa import EMaterial

m309 = EMaterial(name="Sepiolite", color=(74, 151, 62))
m309.set_density("g/cm3", 2.140000)
m309.add_nuclide("H1", 2.978381e-01)
m309.add_nuclide("H2", 3.425532e-05)
m309.add_nuclide("O16", 4.881726e-01)
m309.add_nuclide("O17", 1.859574e-04)
m309.add_nuclide("O18", 1.003191e-03)
m309.add_nuclide("Mg24", 6.722553e-02)
m309.add_nuclide("Mg25", 8.510638e-03)
m309.add_nuclide("Mg26", 9.370213e-03)
m309.add_nuclide("Si28", 1.177315e-01)
m309.add_nuclide("Si29", 5.980851e-03)
m309.add_nuclide("Si30", 3.947234e-03)
