



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ApiResponse,
        EmptyArray,
        GroupedValueCollectionResponse,
        Links,
        Location,
        Measurement,
        Meta,
        RefDevice,
        Resource,
        StringCollectionResponse,
        Thing,
        ThingCollectionResponse,
        ThingResponse,
        ThingResponseData,
        ThingResponseDataValues,
        ThingType,
        ThingTypeCollectionResponse,
        Value,
        ValueCollectionResponse,
    )
    from .errors import BadRequestError, ConflictError, ForbiddenError, InternalServerError, NotFoundError
    from . import lookup, things
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .things import (
        GetThingsIdRequestDistinct,
        GetThingsIdRequestOp,
        GetThingsIdRequestOptions,
        GetThingsIdRequestTimerel,
        GetThingsIdRequestTimeunit,
        GetThingsRequestOp,
        GetThingsResponse,
        GetThingsValuesRequestDistinct,
        GetThingsValuesRequestOp,
        GetThingsValuesRequestOptions,
        GetThingsValuesRequestTimerel,
        GetThingsValuesRequestTimeunit,
        GetThingsValuesResponse,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ApiResponse": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "EmptyArray": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetThingsIdRequestDistinct": ".things",
    "GetThingsIdRequestOp": ".things",
    "GetThingsIdRequestOptions": ".things",
    "GetThingsIdRequestTimerel": ".things",
    "GetThingsIdRequestTimeunit": ".things",
    "GetThingsRequestOp": ".things",
    "GetThingsResponse": ".things",
    "GetThingsValuesRequestDistinct": ".things",
    "GetThingsValuesRequestOp": ".things",
    "GetThingsValuesRequestOptions": ".things",
    "GetThingsValuesRequestTimerel": ".things",
    "GetThingsValuesRequestTimeunit": ".things",
    "GetThingsValuesResponse": ".things",
    "GroupedValueCollectionResponse": ".types",
    "InternalServerError": ".errors",
    "Links": ".types",
    "Location": ".types",
    "Measurement": ".types",
    "Meta": ".types",
    "NotFoundError": ".errors",
    "RefDevice": ".types",
    "Resource": ".types",
    "StringCollectionResponse": ".types",
    "Thing": ".types",
    "ThingCollectionResponse": ".types",
    "ThingResponse": ".types",
    "ThingResponseData": ".types",
    "ThingResponseDataValues": ".types",
    "ThingType": ".types",
    "ThingTypeCollectionResponse": ".types",
    "Value": ".types",
    "ValueCollectionResponse": ".types",
    "__version__": ".version",
    "lookup": ".lookup",
    "things": ".things",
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
    "AsyncFernApi",
    "BadRequestError",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "EmptyArray",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetThingsIdRequestDistinct",
    "GetThingsIdRequestOp",
    "GetThingsIdRequestOptions",
    "GetThingsIdRequestTimerel",
    "GetThingsIdRequestTimeunit",
    "GetThingsRequestOp",
    "GetThingsResponse",
    "GetThingsValuesRequestDistinct",
    "GetThingsValuesRequestOp",
    "GetThingsValuesRequestOptions",
    "GetThingsValuesRequestTimerel",
    "GetThingsValuesRequestTimeunit",
    "GetThingsValuesResponse",
    "GroupedValueCollectionResponse",
    "InternalServerError",
    "Links",
    "Location",
    "Measurement",
    "Meta",
    "NotFoundError",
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
    "__version__",
    "lookup",
    "things",
]
