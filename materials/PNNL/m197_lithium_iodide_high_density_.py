# 197 - Lithium Iodide (high density)
# Density = 4.08 g/cm3 from page 235 of Radiation Detection and Measurement by Glenn F. Knoll, 3rd edition, John Wiley & Sons, 2000.
# MatWeb Material Property Data www.matweb.com lists density of 4.06 g/cm3.

from elsa import EMaterial

m197 = EMaterial(name="Lithium Iodide (high density)", color=(9, 128, 246))
m197.set_density("g/cm3", 4.080000)
m197.add_nuclide("Li6", 3.795000e-02)
m197.add_nuclide("Li7", 4.620500e-01)
m197.add_nuclide("I127", 5.000000e-01)
