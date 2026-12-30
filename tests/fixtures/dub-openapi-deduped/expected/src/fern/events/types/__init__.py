



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .list_events_request_event import ListEventsRequestEvent
    from .list_events_request_interval import ListEventsRequestInterval
    from .list_events_request_order import ListEventsRequestOrder
    from .list_events_request_sort_by import ListEventsRequestSortBy
    from .list_events_request_trigger import ListEventsRequestTrigger
    from .list_events_response import ListEventsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ListEventsRequestEvent": ".list_events_request_event",
    "ListEventsRequestInterval": ".list_events_request_interval",
    "ListEventsRequestOrder": ".list_events_request_order",
    "ListEventsRequestSortBy": ".list_events_request_sort_by",
    "ListEventsRequestTrigger": ".list_events_request_trigger",
    "ListEventsResponse": ".list_events_response",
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
    "ListEventsRequestEvent",
    "ListEventsRequestInterval",
    "ListEventsRequestOrder",
    "ListEventsRequestSortBy",
    "ListEventsRequestTrigger",
    "ListEventsResponse",
]
