# Copyright 2026, Battelle Energy Alliance, LLC, ALL RIGHTS RESERVED

import openmc


class MultiCallWrapper:

    @staticmethod
    def CallSurfacePlus(surfaceGenerator, **generator_arguments) -> list[openmc.Region]:
        nRegion = None
        for key, value in generator_arguments.items():
            if isinstance(value, list) and nRegion is None:
                nRegion = len(value)
            elif isinstance(value, list):
                assert (
                    len(value) == nRegion
                ), f"All list in generator_arguments must have the same length. Check at least '{key}'."
        if nRegion is None:
            nRegion = 1
        regions = []
        for i in range(0, nRegion):
            kwargs = {}
            for key, value in generator_arguments.items():
                if isinstance(value, list):
                    kwargs[key] = value[i]
                else:
                    kwargs[key] = value
            region = +surfaceGenerator(**kwargs)
            regions.append(region)
        return regions

    @staticmethod
    def CallSurfaceMinus(
        surfaceGenerator, **generator_arguments
    ) -> list[openmc.Region]:
        nRegion = None
        for key, value in generator_arguments.items():
            if isinstance(value, list) and nRegion is None:
                nRegion = len(value)
            elif isinstance(value, list):
                assert (
                    len(value) == nRegion
                ), f"All list in generator_arguments must have the same length. Check at least '{key}'."
        if nRegion is None:
            nRegion = 1
        regions = []
        for i in range(0, nRegion):
            kwargs = {}
            for key, value in generator_arguments.items():
                if isinstance(value, list):
                    kwargs[key] = value[i]
                else:
                    kwargs[key] = value
            region = -surfaceGenerator(**kwargs)
            regions.append(region)
        return regions

    @staticmethod
    def CallGenerator(regionGenerator, **generator_arguments) -> list[openmc.Region]:
        nRegion = None
        for key, value in generator_arguments.items():
            if isinstance(value, list) and nRegion is None:
                nRegion = len(value)
            elif isinstance(value, list):
                assert (
                    len(value) == nRegion
                ), f"All list in generator_arguments must have the same length. Check at least '{key}'."
        if nRegion is None:
            nRegion = 1
        regions = []
        for i in range(0, nRegion):
            kwargs = {}
            for key, value in generator_arguments.items():
                if isinstance(value, list):
                    kwargs[key] = value[i]
                else:
                    kwargs[key] = value
            region = regionGenerator(**kwargs)
            regions.append(region)
        return regions
