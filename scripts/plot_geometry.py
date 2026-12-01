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
        if key in ["overlap"]:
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
    "res": "28.35",
    "x0s": "",
    "y0s": "",
    "z0s": "",
    "exportPath": "model.xml",
    "overlap": "False",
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
res = float(options["res"])
x0s = [float(x0) for x0 in options["x0s"].split(",")] if len(options["x0s"]) > 0 else []
y0s = [float(y0) for y0 in options["y0s"].split(",")] if len(options["y0s"]) > 0 else []
z0s = [float(z0) for z0 in options["z0s"].split(",")] if len(options["z0s"]) > 0 else []
exportPath = str(options["exportPath"])
overlap = bool(options["overlap"])


print("------OPTIONS:")
print("xmin      : ", xmin)
print("ymin      : ", ymin)
print("zmin      : ", zmin)
print("xmax      : ", xmax)
print("ymax      : ", ymax)
print("zmax      : ", zmax)
print("res       : ", res)
print("x0s       : ", x0s)
print("y0s       : ", y0s)
print("z0s       : ", z0s)
print("exportPath: ", exportPath)
print("overlap   : ", overlap)
print("--------------")

universe, eMaterials, eParameters = ModelManager.load_root(path)

colors = eMaterials.get_colors()
geometry = GeometryManager.universe_only(universe)

plots = openmc.Plots()
for z0 in z0s:
    plots.append(
        PlotManager.z_plot(colors, z0, (xmin, xmax), (ymin, ymax), res, overlap)
    )
for y0 in y0s:
    plots.append(
        PlotManager.y_plot(colors, y0, (xmin, xmax), (zmin, zmax), res, overlap)
    )
for x0 in x0s:
    plots.append(
        PlotManager.x_plot(colors, x0, (ymin, ymax), (zmin, zmax), res, overlap)
    )

model = EModel(geometry, eMaterials, None, None, plots)
model.export_to_model_xml(exportPath)
