



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        A3D0997507D30B809Dddae561603021CRequestGender,
        A3D0997507D30B809Dddae561603021CResponse,
        Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response,
        D8A40967986D4Ecaaa24C601E38F6C16Response,
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender,
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
        TwoDd578Ff7Aba2721293Dac66833B27D1Response,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "A3D0997507D30B809Dddae561603021CRequestGender": ".types",
    "A3D0997507D30B809Dddae561603021CResponse": ".types",
    "Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response": ".types",
    "D8A40967986D4Ecaaa24C601E38F6C16Response": ".types",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender": ".types",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response": ".types",
    "TwoDd578Ff7Aba2721293Dac66833B27D1Response": ".types",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "A3D0997507D30B809Dddae561603021CRequestGender",
    "A3D0997507D30B809Dddae561603021CResponse",
    "Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response",
    "D8A40967986D4Ecaaa24C601E38F6C16Response",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response",
    "TwoDd578Ff7Aba2721293Dac66833B27D1Response",
]
