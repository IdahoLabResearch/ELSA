# fmt: off
# A basic UO2 composition with a 4.5% enrichment.

import elsa
from models.simple_model.options import eParameters

fuel_temperature = eParameters.get("fuel_temperature").value

uo2 = elsa.EMaterial(name="uo2", temperature=fuel_temperature, color=(255, 40, 40))
uo2.set_density("g/cm3", 10.307)
uo2.add_nuclide("U235", 0.045)
uo2.add_nuclide("U238", 0.955)
uo2.add_nuclide("O16", 2.0)
