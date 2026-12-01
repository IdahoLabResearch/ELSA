# fmt: off
# A simple water composition

import elsa

water = elsa.EMaterial(name="water", color=(40, 40, 255))
water.set_density("g/cm3", 0.76)
water.add_nuclide("H1", 2.0)
water.add_nuclide("O16", 1.0)
water.add_s_alpha_beta("c_H_in_H2O")
