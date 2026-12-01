# 195 - Lithium Gadolinium Borate (LGB)
# 'Lithium gadolinium borate in plastic scintillator as an antineutrino detection material', Peter C. Nelson, Monterey, CA, Naval Postgraduate School https://core.ac.uk/download/pdf/36698968.pdf

from elsa import EMaterial

m195 = EMaterial(name="Lithium Gadolinium Borate (LGB)", color=(6, 123, 243))
m195.set_density("g/cm3", 3.500000)
m195.add_nuclide("Li6", 3.157895e-01)
m195.add_nuclide("B10", 1.578947e-01)
m195.add_nuclide("O16", 4.725332e-01)
m195.add_nuclide("O17", 1.800000e-04)
m195.add_nuclide("O18", 9.710526e-04)
m195.add_nuclide("Gd152", 1.052632e-04)
m195.add_nuclide("Gd154", 1.147368e-03)
m195.add_nuclide("Gd155", 7.789474e-03)
m195.add_nuclide("Gd156", 1.077368e-02)
m195.add_nuclide("Gd157", 8.236842e-03)
m195.add_nuclide("Gd158", 1.307368e-02)
m195.add_nuclide("Gd160", 1.150526e-02)
