



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter,
        AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor,
        AnkoleWebAiGatewayFilesControllerCreateRequestPurpose,
        AnkoleWebAiGatewayFilesControllerCreateResponse,
        AnkoleWebAiGatewayFilesControllerCreateResponseObject,
        AnkoleWebAiGatewayFilesControllerCreateResponsePurpose,
        AnkoleWebAiGatewayFilesControllerCreateResponseStatus,
        AnkoleWebAiGatewayFilesControllerDeleteResponse,
        AnkoleWebAiGatewayFilesControllerDeleteResponseObject,
        AnkoleWebAiGatewayFilesControllerIndexRequestOrder,
        AnkoleWebAiGatewayFilesControllerIndexRequestPurpose,
        AnkoleWebAiGatewayFilesControllerIndexResponse,
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItem,
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject,
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose,
        AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus,
        AnkoleWebAiGatewayFilesControllerIndexResponseObject,
        AnkoleWebAiGatewayFilesControllerShowResponse,
        AnkoleWebAiGatewayFilesControllerShowResponseObject,
        AnkoleWebAiGatewayFilesControllerShowResponsePurpose,
        AnkoleWebAiGatewayFilesControllerShowResponseStatus,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateRequestPurpose": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateResponse": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateResponseObject": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateResponsePurpose": ".types",
    "AnkoleWebAiGatewayFilesControllerCreateResponseStatus": ".types",
    "AnkoleWebAiGatewayFilesControllerDeleteResponse": ".types",
    "AnkoleWebAiGatewayFilesControllerDeleteResponseObject": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexRequestOrder": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexRequestPurpose": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponse": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItem": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus": ".types",
    "AnkoleWebAiGatewayFilesControllerIndexResponseObject": ".types",
    "AnkoleWebAiGatewayFilesControllerShowResponse": ".types",
    "AnkoleWebAiGatewayFilesControllerShowResponseObject": ".types",
    "AnkoleWebAiGatewayFilesControllerShowResponsePurpose": ".types",
    "AnkoleWebAiGatewayFilesControllerShowResponseStatus": ".types",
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
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter",
    "AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor",
    "AnkoleWebAiGatewayFilesControllerCreateRequestPurpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponse",
    "AnkoleWebAiGatewayFilesControllerCreateResponseObject",
    "AnkoleWebAiGatewayFilesControllerCreateResponsePurpose",
    "AnkoleWebAiGatewayFilesControllerCreateResponseStatus",
    "AnkoleWebAiGatewayFilesControllerDeleteResponse",
    "AnkoleWebAiGatewayFilesControllerDeleteResponseObject",
    "AnkoleWebAiGatewayFilesControllerIndexRequestOrder",
    "AnkoleWebAiGatewayFilesControllerIndexRequestPurpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponse",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItem",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose",
    "AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus",
    "AnkoleWebAiGatewayFilesControllerIndexResponseObject",
    "AnkoleWebAiGatewayFilesControllerShowResponse",
    "AnkoleWebAiGatewayFilesControllerShowResponseObject",
    "AnkoleWebAiGatewayFilesControllerShowResponsePurpose",
    "AnkoleWebAiGatewayFilesControllerShowResponseStatus",
]
