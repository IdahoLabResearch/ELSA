# fmt: off
# # A 304 steel composition

import elsa

steel = elsa.EMaterial(name="steel", color=(100, 100, 100))
steel.set_density("g/cm3", 7.9)
steel.add_element("Fe", 0.66345, "wo")
steel.add_element("Cr", 0.2000, "wo")
steel.add_element("Ni", 0.1050, "wo")
steel.add_element("Mn", 0.0200, "wo")
steel.add_element("Si", 0.0100, "wo")
steel.add_element("C", 0.0008, "wo")
steel.add_element("P", 0.00045, "wo")
steel.add_element("S", 0.0003, "wo")
