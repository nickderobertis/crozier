



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_response import ApiResponse
    from .empty_array import EmptyArray
    from .grouped_value_collection_response import GroupedValueCollectionResponse
    from .links import Links
    from .location import Location
    from .measurement import Measurement
    from .meta import Meta
    from .ref_device import RefDevice
    from .resource import Resource
    from .string_collection_response import StringCollectionResponse
    from .thing import Thing
    from .thing_collection_response import ThingCollectionResponse
    from .thing_response import ThingResponse
    from .thing_response_data import ThingResponseData
    from .thing_response_data_values import ThingResponseDataValues
    from .thing_type import ThingType
    from .thing_type_collection_response import ThingTypeCollectionResponse
    from .value import Value
    from .value_collection_response import ValueCollectionResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ApiResponse": ".api_response",
    "EmptyArray": ".empty_array",
    "GroupedValueCollectionResponse": ".grouped_value_collection_response",
    "Links": ".links",
    "Location": ".location",
    "Measurement": ".measurement",
    "Meta": ".meta",
    "RefDevice": ".ref_device",
    "Resource": ".resource",
    "StringCollectionResponse": ".string_collection_response",
    "Thing": ".thing",
    "ThingCollectionResponse": ".thing_collection_response",
    "ThingResponse": ".thing_response",
    "ThingResponseData": ".thing_response_data",
    "ThingResponseDataValues": ".thing_response_data_values",
    "ThingType": ".thing_type",
    "ThingTypeCollectionResponse": ".thing_type_collection_response",
    "Value": ".value",
    "ValueCollectionResponse": ".value_collection_response",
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
    "ApiResponse",
    "EmptyArray",
    "GroupedValueCollectionResponse",
    "Links",
    "Location",
    "Measurement",
    "Meta",
    "RefDevice",
    "Resource",
    "StringCollectionResponse",
    "Thing",
    "ThingCollectionResponse",
    "ThingResponse",
    "ThingResponseData",
    "ThingResponseDataValues",
    "ThingType",
    "ThingTypeCollectionResponse",
    "Value",
    "ValueCollectionResponse",
]
