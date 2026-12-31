



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .a3d0997507d30b809dddae561603021c_request_gender import A3D0997507D30B809Dddae561603021CRequestGender
    from .a3d0997507d30b809dddae561603021c_response import A3D0997507D30B809Dddae561603021CResponse
    from .aa993c0c10bb692fa7fa6f326ce2cbb4response import Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response
    from .d8a40967986d4ecaaa24c601e38f6c16response import D8A40967986D4Ecaaa24C601E38F6C16Response
    from .nine_hundred_three_f2e0df1a8857bee538fc055417f0request_gender import (
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender,
    )
    from .nine_hundred_three_f2e0df1a8857bee538fc055417f0response import (
        NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response,
    )
    from .two_dd578ff7aba2721293dac66833b27d1response import TwoDd578Ff7Aba2721293Dac66833B27D1Response
_dynamic_imports: typing.Dict[str, str] = {
    "A3D0997507D30B809Dddae561603021CRequestGender": ".a3d0997507d30b809dddae561603021c_request_gender",
    "A3D0997507D30B809Dddae561603021CResponse": ".a3d0997507d30b809dddae561603021c_response",
    "Aa993C0C10Bb692Fa7Fa6F326Ce2Cbb4Response": ".aa993c0c10bb692fa7fa6f326ce2cbb4response",
    "D8A40967986D4Ecaaa24C601E38F6C16Response": ".d8a40967986d4ecaaa24c601e38f6c16response",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0RequestGender": ".nine_hundred_three_f2e0df1a8857bee538fc055417f0request_gender",
    "NineHundredThreeF2E0Df1A8857Bee538Fc055417F0Response": ".nine_hundred_three_f2e0df1a8857bee538fc055417f0response",
    "TwoDd578Ff7Aba2721293Dac66833B27D1Response": ".two_dd578ff7aba2721293dac66833b27d1response",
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
