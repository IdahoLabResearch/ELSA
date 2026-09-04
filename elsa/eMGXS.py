# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import numpy as np
import h5py


class EMGXS(dict):
    """
    A dict-based class for storing cross-section data.
    The nested dict structure (with np.ndarray leaves) is populated
    via the `from_hdf5` class method, not during initialisation.
    """

    def __init__(self):
        super().__init__()

    def replace(self, name: str, source: "EMGXS") -> None:
        """
        Replace a material's data in-place from a source EMGXS.

        Parameters
        ----------
        name : str
            Name of the material to replace (e.g. "dome_hd_concrete").
        source : EMGXS
            Source EMGXS object to copy from.
        """
        assert name in source, f"'{name}' not found in source EMGXS."
        self[name] = source[name]

    def total_correction(self, name:str, correctionVector:np.ndarray, temperature:str="294K"):
        """
        Tune a material's total cross section by a per-group correction factor,
        and adjust the P0 (zeroth-order) self-scatter term so that the moment-0
        conservation identity sum_g'(scatter[g, g', order=0]) == total[g] - absorption[g]
        is preserved. Absorption and all higher-order scattering moments (P1+)
        are left untouched. Modifies the EMGXS instance in place.
 
        DISCLAIMER
        ----------
        This method assumes the HDF5 'scatter_matrix' dataset is flattened using
        the scatter_shape convention "[G][G'][Order]" (Order is the fastest-varying
        / innermost dimension), which is the layout written by OpenMC's
        `openmc.mgxs.Library.create_mg_library()` / `XSdata.set_scatter_matrix_mgxs()`
        pipeline. It is NOT valid for data using the "[Order][G][G']" or
        "[Order][G'][G]" conventions (Order outermost), which are also documented,
        valid mgxs.h5 layouts. Verify `self[name]["attrs"]["scatter_shape"]` equals
        "[G][G'][Order]" before calling this on a new/unfamiliar mgxs.h5 file.
 
        Parameters
        ----------
        name : str
            Name of the material to correct (e.g. "dome_water").
        correctionVector : np.ndarray
            Per-group multiplicative correction applied to the total cross
            section. Length must equal the number of energy groups. Note the
            vector is reversed (np.flip) before being applied, to align with
            the mgxs.h5 group ordering (group 1 = fastest/highest-energy).
        temperature : str
            Temperature key to correct (e.g. "294K"). Defaults to "294K".
        """
        node = self[name][temperature]
        # Read XS
        order = self[name]["attrs"]["order"]
        gmin = node["scatter_data"]["g_min"]["value"]
        gmax = node["scatter_data"]["g_max"]["value"]
        scatter = node["scatter_data"]["scatter_matrix"]["value"]
        total  = node["total"]["value"]
        absorption = node["absorption"]["value"]
        # Update Total
        newTotal = total * np.flip(correctionVector)
        # Update scatter
        newScatter = np.zeros_like(scatter)
        nG = len(gmin)
        old_xss = np.array(total - absorption)
        new_xss = np.array(newTotal - absorption)
        for i in range(order+1):
            iStart = 0
            for g in range(nG):
                gStart = gmin[g]-1
                gEnd = gmax[g]
                iEnd = iStart + (gEnd-gStart)
                dxss = new_xss[g] - old_xss[g]
                dg = g - gStart
                newScatter[i::order+1][iStart:iEnd] = scatter[i::order+1][iStart:iEnd]
                if i==0:
                    newScatter[i::order+1][iStart+dg] += dxss
                iStart = iEnd
        # Update mgxs
        node["scatter_data"]["scatter_matrix"]["value"] = newScatter
        node["total"]["value"] = newTotal

    def export_to_hdf5(self, path: str = "mgxs.h5") -> None:
        """
        Export the EMGXS dict structure back to an HDF5 file,
        mirroring the layout produced by `from_hdf5`.

        Structure
        ---------
        dict with 'attrs' key         -> HDF5 Group  (attrs written as HDF5 attributes)
        dict with 'value' + 'attrs'   -> HDF5 Dataset (attrs written as HDF5 attributes)

        Parameters
        ----------
        path : str
            Destination path for the .h5 file. Defaults to 'mgxs.h5'.
            Overwrites silently if the file already exists.
        """

        def _is_dataset(node: dict) -> bool:
            """A dataset node carries a 'value' key alongside 'attrs'."""
            return isinstance(node, dict) and "value" in node

        def _write_attrs(h5_obj, attrs: dict) -> None:
            """Write a plain dict of attributes onto a Group or Dataset."""
            for key, val in attrs.items():
                h5_obj.attrs[key] = val

        def _write_group(h5_group, node: dict) -> None:
            """Recursively write a nested dict into an h5py Group."""
            for key, item in node.items():
                if key == "attrs":
                    _write_attrs(h5_group, item)
                elif _is_dataset(item):
                    ds = h5_group.create_dataset(key, data=item["value"])
                    _write_attrs(ds, item.get("attrs", {}))
                elif isinstance(item, dict):
                    subgroup = h5_group.create_group(key)
                    _write_group(subgroup, item)

        with h5py.File(path, "w") as f:   # "w" truncates/overwrites existing file
            _write_group(f, self)

    @classmethod
    def from_hdf5(cls, path: str = "mgxs.h5") -> "EMGXS":
        """
        Construct an EMGXS instance by recursively loading an HDF5 file.

        Structure
        ---------
        HDF5 Group  -> dict with an 'attrs' key + one key per child
        HDF5 Dataset -> {'value': np.ndarray, 'attrs': dict}

        Parameters
        ----------
        path : str
            Path to the .h5 file. Defaults to 'mgxs.h5'.

        Returns
        -------
        EMGXS
        """

        def _load_attrs(h5_obj) -> dict:
            """Load all attributes of a Group or Dataset into a plain dict."""
            return {key: val for key, val in h5_obj.attrs.items()}

        def _load_group(h5_group) -> dict:
            """Recursively convert an h5py Group into a nested dict."""
            node = {"attrs": _load_attrs(h5_group)}
            for key, item in h5_group.items():
                if isinstance(item, h5py.Group):
                    node[key] = _load_group(item)
                elif isinstance(item, h5py.Dataset):
                    node[key] = {
                        "value": item[()],
                        "attrs": _load_attrs(item),
                    }
            return node

        instance = cls()
        with h5py.File(path, "r") as f:
            instance.update(_load_group(f))

        return instance
