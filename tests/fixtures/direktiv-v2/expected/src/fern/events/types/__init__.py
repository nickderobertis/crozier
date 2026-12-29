



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2namespaces_namespace_events_history_response import GetApiV2NamespacesNamespaceEventsHistoryResponse
    from .get_api_v2namespaces_namespace_events_history_response_data_item import (
        GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_events_history_response_data_item_event import (
        GetApiV2NamespacesNamespaceEventsHistoryResponseDataItemEvent,
    )
    from .get_api_v2namespaces_namespace_events_history_response_meta import (
        GetApiV2NamespacesNamespaceEventsHistoryResponseMeta,
    )
    from .get_api_v2namespaces_namespace_events_listeners_listener_id_response import (
        GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse,
    )
    from .get_api_v2namespaces_namespace_events_listeners_listener_id_response_data import (
        GetApiV2NamespacesNamespaceEventsListenersListenerIdResponseData,
    )
    from .get_api_v2namespaces_namespace_events_listeners_response import (
        GetApiV2NamespacesNamespaceEventsListenersResponse,
    )
    from .get_api_v2namespaces_namespace_events_listeners_response_data_item import (
        GetApiV2NamespacesNamespaceEventsListenersResponseDataItem,
    )
    from .get_api_v2namespaces_namespace_events_listeners_response_meta import (
        GetApiV2NamespacesNamespaceEventsListenersResponseMeta,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2NamespacesNamespaceEventsHistoryResponse": ".get_api_v2namespaces_namespace_events_history_response",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem": ".get_api_v2namespaces_namespace_events_history_response_data_item",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseDataItemEvent": ".get_api_v2namespaces_namespace_events_history_response_data_item_event",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseMeta": ".get_api_v2namespaces_namespace_events_history_response_meta",
    "GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse": ".get_api_v2namespaces_namespace_events_listeners_listener_id_response",
    "GetApiV2NamespacesNamespaceEventsListenersListenerIdResponseData": ".get_api_v2namespaces_namespace_events_listeners_listener_id_response_data",
    "GetApiV2NamespacesNamespaceEventsListenersResponse": ".get_api_v2namespaces_namespace_events_listeners_response",
    "GetApiV2NamespacesNamespaceEventsListenersResponseDataItem": ".get_api_v2namespaces_namespace_events_listeners_response_data_item",
    "GetApiV2NamespacesNamespaceEventsListenersResponseMeta": ".get_api_v2namespaces_namespace_events_listeners_response_meta",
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
    "GetApiV2NamespacesNamespaceEventsHistoryResponse",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseDataItem",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseDataItemEvent",
    "GetApiV2NamespacesNamespaceEventsHistoryResponseMeta",
    "GetApiV2NamespacesNamespaceEventsListenersListenerIdResponse",
    "GetApiV2NamespacesNamespaceEventsListenersListenerIdResponseData",
    "GetApiV2NamespacesNamespaceEventsListenersResponse",
    "GetApiV2NamespacesNamespaceEventsListenersResponseDataItem",
    "GetApiV2NamespacesNamespaceEventsListenersResponseMeta",
]
