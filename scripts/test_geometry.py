# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

from elsa import *
import sys


def process_arguments(args: list[str], defaultOptions: dict):
    options = dict(defaultOptions)
    for arg in args[1:]:
        key, value = arg.split("=")
        if key not in list(defaultOptions.keys()):
            raise KeyError(f"Unknown option '{key}'.")
        options[key] = value
        if key in ["addSphere"]:
            assert value in [
                "True",
                "False",
            ], f"Keyword {key} must be 'True' or 'False'"
    return options


path = sys.argv[1]
defaultOptions = {
    "xmin": "-100.",
    "ymin": "-100.",
    "zmin": "-100.",
    "xmax": "+100.",
    "ymax": "+100.",
    "zmax": "+100.",
    "addSphere": "False",
    "rSphere": "6.93",
    "boundary_type": "reflective",
    "density": "18.74",
    "enrichment": "0.937",
    "exportPath": "model.xml",
    "particles": "1000",
    "batches": "500",
    "inactive": "10",
}

if len(sys.argv) > 2:
    options = process_arguments(sys.argv[1:], defaultOptions)
else:
    options = defaultOptions

xmin = float(options["xmin"])
ymin = float(options["ymin"])
zmin = float(options["zmin"])
xmax = float(options["xmax"])
ymax = float(options["ymax"])
zmax = float(options["zmax"])
addSphere = False if options["addSphere"] == "False" else True
rSphere = float(options["rSphere"])
boundary_type = str(options["boundary_type"])
density = float(options["density"])
enrichment = float(options["enrichment"])
exportPath = str(options["exportPath"])
particles = int(options["particles"])
batches = int(options["batches"])
inactive = int(options["inactive"])

print("------OPTIONS:")
print("xmin          :", xmin)
print("ymin          :", ymin)
print("zmin          :", zmin)
print("xmax          :", xmax)
print("ymax          :", ymax)
print("zmax          :", zmax)
print("addSphere     :", addSphere)
print("rSphere       :", rSphere)
print("boundary_type :", boundary_type)
print("density       :", density)
print("enrichment    :", enrichment)
print("exportPath    :", exportPath)
print("particles     :", particles)
print("batches       :", batches)
print("inactive      :", inactive)
print("--------------")

x0 = 0.5 * (xmin + xmax)
y0 = 0.5 * (ymin + ymax)
z0 = 0.5 * (zmin + zmax)

universe, eMaterials, eParameters = ModelManager.load_root(path)

if addSphere:
    fuel = EMaterial(color=(255, 0, 0))
    fuel.set_density("g/cc", density)
    fuel.add_nuclide("U235", enrichment)
    fuel.add_nuclide("U238", 1 - enrichment)
    eMaterials.append(fuel)
    x0 = 0.5 * (xmin + xmax)
    y0 = 0.5 * (ymin + ymax)
    z0 = 0.5 * (zmin + zmax)
    sphere = openmc.Sphere(x0, y0, z0, r=rSphere)
    cell01 = openmc.Cell(fill=fuel, region=-sphere)
    cell02 = openmc.Cell(fill=universe, region=+sphere)
    geomUniverse = openmc.Universe(cells=[cell01, cell02])
else:
    geomUniverse = universe

world = RegionGenerator.WorldBox(
    xmin, xmax, ymin, ymax, zmin, zmax, boundary_type=boundary_type
)
geometry = GeometryManager.from_universe_and_region(geomUniverse, world)

settings = SettingsManager.quick_settings(particles, batches, inactive, (x0, y0, z0))

model = EModel(geometry, eMaterials, settings, None, None)
model.export_to_model_xml(exportPath)
