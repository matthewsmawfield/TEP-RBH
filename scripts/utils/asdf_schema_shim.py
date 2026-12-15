"""
asdf schema-version alias shim.

The operational CRDS reference files are written against asdf-transform schema
versions (identity-1.4.0, remap_axes-1.5.0, polynomial-1.3.0, add/subtract/
compose/concatenate-1.4.0) that the installed asdf-transform-schemas 0.6.0 does
not ship, so asdf falls back to raw dicts and jwst's assign_wcs crashes. These
transforms are mathematically stable across the version bump; this shim
registers converters for the exact missing tags using the existing
asdf-astropy converter implementations.

Import this module BEFORE opening any reference files.
"""
import asdf
from asdf.extension import Converter, Extension

from asdf_astropy.converters.transform.compound import CompoundConverter
from asdf_astropy.converters.transform.mappings import IdentityConverter, RemapAxesConverter
from asdf_astropy.converters.transform.polynomial import PolynomialConverter

_T = "tag:stsci.edu:asdf/transform/"


class CompoundExactConverter(CompoundConverter):
    tags = (
        _T + "add-1.4.0",
        _T + "subtract-1.4.0",
        _T + "compose-1.4.0",
        _T + "concatenate-1.4.0",
    )


class IdentityExactConverter(IdentityConverter):
    tags = (_T + "identity-1.4.0",)


class RemapAxesExactConverter(RemapAxesConverter):
    tags = (_T + "remap_axes-1.5.0",)


class PolynomialExactConverter(PolynomialConverter):
    tags = (_T + "polynomial-1.3.0",)


class _ShimExtension(Extension):
    extension_uri = "asdf://tep-rbh/schema-shim-1.0"
    converters = [
        CompoundExactConverter(),
        IdentityExactConverter(),
        RemapAxesExactConverter(),
        PolynomialExactConverter(),
    ]


def install():
    cfg = asdf.get_config()
    uri = _ShimExtension.extension_uri
    for ext in cfg.extensions:
        if getattr(ext, "extension_uri", None) == uri:
            return
    cfg.add_extension(_ShimExtension())


install()
