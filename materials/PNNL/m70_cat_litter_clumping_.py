# 70 - Cat litter (clumping)
# About 69% of the cat litter market is for clumping cat litter.  Clumping cat litter usually consists of granulated bentonite clay (calcium bentonite/montmorillonite) and often contains quartz or diatomaceous earth.  Cat litter may also contain silica, i.e. silicon dioxide, (http://en.wikipedia.org/wiki/Cat_litter).  The clumping cat litter, specified here is assumed to be composed of 100 wt% sodium-calcium bentonite based on the mineral montmorillonite, which has an average density of 2.35 g/cm3.  Formula and weight fractions are from http://webmineral.com/data/Montmorillonite.shtml.  The formula here is Na0.2Ca0.1Al2Si4O10(OH)2(H2O)10.  Density for various types of clumping cat litter = 0.9 to 1.1 g/cm3 at http://www.purapet.com/clumping-cat-litter/.  The density was chosen to be the maximum value of 1.1 g/cm3.  To bound cat litter or other naturally occurring radioactive material (NORM), a mineral such as potassium aluminum silicate (KAlSi3O8) is sometimes used.  Cat litter can also be called kitty litter.

from elsa import EMaterial

m70 = EMaterial(name="Cat litter (clumping)", color=(84, 65, 123))
m70.set_density("g/cm3", 1.100000)
m70.add_nuclide("H1", 4.373821e-01)
m70.add_nuclide("H2", 5.030473e-05)
m70.add_nuclide("O16", 4.362595e-01)
m70.add_nuclide("O17", 1.661824e-04)
m70.add_nuclide("O18", 8.965104e-04)
m70.add_nuclide("Na23", 3.987715e-03)
m70.add_nuclide("Al27", 3.976182e-02)
m70.add_nuclide("Si28", 7.332462e-02)
m70.add_nuclide("Si29", 3.724948e-03)
m70.add_nuclide("Si30", 2.458386e-03)
m70.add_nuclide("Ca40", 1.927098e-03)
m70.add_nuclide("Ca42", 1.286176e-05)
m70.add_nuclide("Ca43", 2.683675e-06)
m70.add_nuclide("Ca44", 4.146775e-05)
m70.add_nuclide("Ca46", 7.951631e-08)
m70.add_nuclide("Ca48", 3.717387e-06)
