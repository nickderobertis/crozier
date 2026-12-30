



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        WebhooksCreateRequestEventsItem,
        WebhooksCreateResponse,
        WebhooksCreateResponseData,
        WebhooksCreateResponseDataEventsItem,
        WebhooksDeleteResponse,
        WebhooksDeleteResponseData,
        WebhooksGetDeliveriesResponse,
        WebhooksGetDeliveriesResponseDataItem,
        WebhooksGetDeliveriesResponseDataItemEventType,
        WebhooksGetSecretResponse,
        WebhooksGetSecretResponseData,
        WebhooksListResponse,
        WebhooksListResponseDataItem,
        WebhooksListResponseDataItemEventsItem,
        WebhooksRotateSecretResponse,
        WebhooksRotateSecretResponseData,
        WebhooksTestResponse,
        WebhooksTestResponseData,
        WebhooksUpdateRequestEventsItem,
        WebhooksUpdateResponse,
        WebhooksUpdateResponseData,
        WebhooksUpdateResponseDataEventsItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "WebhooksCreateRequestEventsItem": ".types",
    "WebhooksCreateResponse": ".types",
    "WebhooksCreateResponseData": ".types",
    "WebhooksCreateResponseDataEventsItem": ".types",
    "WebhooksDeleteResponse": ".types",
    "WebhooksDeleteResponseData": ".types",
    "WebhooksGetDeliveriesResponse": ".types",
    "WebhooksGetDeliveriesResponseDataItem": ".types",
    "WebhooksGetDeliveriesResponseDataItemEventType": ".types",
    "WebhooksGetSecretResponse": ".types",
    "WebhooksGetSecretResponseData": ".types",
    "WebhooksListResponse": ".types",
    "WebhooksListResponseDataItem": ".types",
    "WebhooksListResponseDataItemEventsItem": ".types",
    "WebhooksRotateSecretResponse": ".types",
    "WebhooksRotateSecretResponseData": ".types",
    "WebhooksTestResponse": ".types",
    "WebhooksTestResponseData": ".types",
    "WebhooksUpdateRequestEventsItem": ".types",
    "WebhooksUpdateResponse": ".types",
    "WebhooksUpdateResponseData": ".types",
    "WebhooksUpdateResponseDataEventsItem": ".types",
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
    "WebhooksCreateRequestEventsItem",
    "WebhooksCreateResponse",
    "WebhooksCreateResponseData",
    "WebhooksCreateResponseDataEventsItem",
    "WebhooksDeleteResponse",
    "WebhooksDeleteResponseData",
    "WebhooksGetDeliveriesResponse",
    "WebhooksGetDeliveriesResponseDataItem",
    "WebhooksGetDeliveriesResponseDataItemEventType",
    "WebhooksGetSecretResponse",
    "WebhooksGetSecretResponseData",
    "WebhooksListResponse",
    "WebhooksListResponseDataItem",
    "WebhooksListResponseDataItemEventsItem",
    "WebhooksRotateSecretResponse",
    "WebhooksRotateSecretResponseData",
    "WebhooksTestResponse",
    "WebhooksTestResponseData",
    "WebhooksUpdateRequestEventsItem",
    "WebhooksUpdateResponse",
    "WebhooksUpdateResponseData",
    "WebhooksUpdateResponseDataEventsItem",
]
