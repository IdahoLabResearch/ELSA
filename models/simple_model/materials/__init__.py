# fmt: off
import elsa

from models.simple_model.materials.uo2 import uo2
from models.simple_model.materials.zircaloy4 import zircaloy4
from models.simple_model.materials.water import water
from models.simple_model.materials.void import void
from models.simple_model.materials.steel import steel

materials = elsa.EMaterials()

materials.append(uo2)
materials.append(zircaloy4)
materials.append(water)
materials.append(void)
materials.append(steel)

if __name__ == "__main__":
    materials.export_to_xml("models/simple_model/materials/materials.xml")
