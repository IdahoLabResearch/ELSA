# fmt: off
# A zirconium composition based on alloy flavor 4

import elsa

zircaloy4 = elsa.EMaterial(name="zircaloy4", color=(204, 204, 204))
zircaloy4.set_density("g/cm3", 6.55)
zircaloy4.add_element("Zr", 0.9793)
zircaloy4.add_element("Sn", 0.0170)
zircaloy4.add_element("Fe", 0.0024)
zircaloy4.add_element("Cr", 0.0013)
