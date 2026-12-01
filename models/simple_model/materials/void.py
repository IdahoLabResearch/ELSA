# fmt: off
# A void composition

import elsa

void = elsa.EMaterial(name="void", color=(226, 255, 255))
void.set_density("sum")
void.add_nuclide("O16", 1.0e-15)
