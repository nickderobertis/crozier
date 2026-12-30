



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .webhooks_create_request_events_item import WebhooksCreateRequestEventsItem
    from .webhooks_create_response import WebhooksCreateResponse
    from .webhooks_create_response_data import WebhooksCreateResponseData
    from .webhooks_create_response_data_events_item import WebhooksCreateResponseDataEventsItem
    from .webhooks_delete_response import WebhooksDeleteResponse
    from .webhooks_delete_response_data import WebhooksDeleteResponseData
    from .webhooks_get_deliveries_response import WebhooksGetDeliveriesResponse
    from .webhooks_get_deliveries_response_data_item import WebhooksGetDeliveriesResponseDataItem
    from .webhooks_get_deliveries_response_data_item_event_type import WebhooksGetDeliveriesResponseDataItemEventType
    from .webhooks_get_secret_response import WebhooksGetSecretResponse
    from .webhooks_get_secret_response_data import WebhooksGetSecretResponseData
    from .webhooks_list_response import WebhooksListResponse
    from .webhooks_list_response_data_item import WebhooksListResponseDataItem
    from .webhooks_list_response_data_item_events_item import WebhooksListResponseDataItemEventsItem
    from .webhooks_rotate_secret_response import WebhooksRotateSecretResponse
    from .webhooks_rotate_secret_response_data import WebhooksRotateSecretResponseData
    from .webhooks_test_response import WebhooksTestResponse
    from .webhooks_test_response_data import WebhooksTestResponseData
    from .webhooks_update_request_events_item import WebhooksUpdateRequestEventsItem
    from .webhooks_update_response import WebhooksUpdateResponse
    from .webhooks_update_response_data import WebhooksUpdateResponseData
    from .webhooks_update_response_data_events_item import WebhooksUpdateResponseDataEventsItem
_dynamic_imports: typing.Dict[str, str] = {
    "WebhooksCreateRequestEventsItem": ".webhooks_create_request_events_item",
    "WebhooksCreateResponse": ".webhooks_create_response",
    "WebhooksCreateResponseData": ".webhooks_create_response_data",
    "WebhooksCreateResponseDataEventsItem": ".webhooks_create_response_data_events_item",
    "WebhooksDeleteResponse": ".webhooks_delete_response",
    "WebhooksDeleteResponseData": ".webhooks_delete_response_data",
    "WebhooksGetDeliveriesResponse": ".webhooks_get_deliveries_response",
    "WebhooksGetDeliveriesResponseDataItem": ".webhooks_get_deliveries_response_data_item",
    "WebhooksGetDeliveriesResponseDataItemEventType": ".webhooks_get_deliveries_response_data_item_event_type",
    "WebhooksGetSecretResponse": ".webhooks_get_secret_response",
    "WebhooksGetSecretResponseData": ".webhooks_get_secret_response_data",
    "WebhooksListResponse": ".webhooks_list_response",
    "WebhooksListResponseDataItem": ".webhooks_list_response_data_item",
    "WebhooksListResponseDataItemEventsItem": ".webhooks_list_response_data_item_events_item",
    "WebhooksRotateSecretResponse": ".webhooks_rotate_secret_response",
    "WebhooksRotateSecretResponseData": ".webhooks_rotate_secret_response_data",
    "WebhooksTestResponse": ".webhooks_test_response",
    "WebhooksTestResponseData": ".webhooks_test_response_data",
    "WebhooksUpdateRequestEventsItem": ".webhooks_update_request_events_item",
    "WebhooksUpdateResponse": ".webhooks_update_response",
    "WebhooksUpdateResponseData": ".webhooks_update_response_data",
    "WebhooksUpdateResponseDataEventsItem": ".webhooks_update_response_data_events_item",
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
