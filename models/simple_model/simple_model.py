# fmt: off
import elsa
from models.simple_model.options import eParameters

# shortcuts
RG = elsa.RegionGenerator

# paths
paths = [
    "models/simple_model/geometries/core.xml",
    "models/simple_model/geometries/excore.xml",
]

universes, materials, _ = elsa.ModelManager.load_roots(paths)

# Name
name = eParameters.get("name").value

# Regions
xlim, ylim, zlim = (-300.0, +300.0), (-300.0, +300.0), (-200.0, +1000.0)

core_region = RG.ZRod(r=165.0, z0=0.00, z1=400.0)
world = RG.WorldBox(*xlim, *ylim, *zlim, boundary_type="vacuum")

# Universes
core_universe, excore_universe = universes
translated_core_universe = elsa.UniverseManager.translate(core_universe, (0.0, 0.0, +200.0))

# Submodel
main_fills = [translated_core_universe, excore_universe]
main_regions = [core_region]
main_names = ["core", "excore"]
submodel = elsa.OnionSubmodel(main_fills, main_regions, "main", main_names)
universe = submodel.universe

# Geometry
geometry = elsa.GeometryManager.from_universe_and_region(universe, world)

# Settings
settings = elsa.SettingsManager.quick_settings(1000, 500, 10, sourcepoint=(0.0, 0.0, +200.0))

# Plots
colors = materials.get_colors()
plots = elsa.openmc.Plots()
plots.append(elsa.PlotManager.z_plot(colors, 200.0, xlim, ylim, res=5))
plots.append(elsa.PlotManager.z_plot(colors, 597.5, xlim, ylim, res=5))
plots.append(elsa.PlotManager.y_plot(colors, 0.0, xlim, zlim, res=5))
plots.append(elsa.PlotManager.x_plot(colors, 0.0, ylim, zlim, res=5))

# Tallies
tallies = elsa.openmc.Tallies()
tallies.append(
    elsa.TallyManager.RegularRectilinearMeshTally(
        ["fission"],
        xlim=(-161.25, +161.25),
        ylim=(-161.25, +161.25),
        zlim=(+20.0, +385.0),
        shape=(15, 15, 1),
    )
)

# * Model export
model = elsa.EModel(geometry, materials, settings, None, plots, eParameters)
if name == "":
    model.export_to_model_xml(f"models/simple_model/simple_model.xml")
else:
    model.export_to_model_xml(f"models/simple_model/simple_model_{name}.xml")
