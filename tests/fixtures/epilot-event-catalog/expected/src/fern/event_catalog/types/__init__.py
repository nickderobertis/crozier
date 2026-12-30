



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .list_events_response import ListEventsResponse
    from .search_event_history_response import SearchEventHistoryResponse
    from .search_event_history_response_next_cursor import SearchEventHistoryResponseNextCursor
    from .search_event_history_v2response import SearchEventHistoryV2Response
    from .search_event_history_v2response_next_cursor import SearchEventHistoryV2ResponseNextCursor
_dynamic_imports: typing.Dict[str, str] = {
    "ListEventsResponse": ".list_events_response",
    "SearchEventHistoryResponse": ".search_event_history_response",
    "SearchEventHistoryResponseNextCursor": ".search_event_history_response_next_cursor",
    "SearchEventHistoryV2Response": ".search_event_history_v2response",
    "SearchEventHistoryV2ResponseNextCursor": ".search_event_history_v2response_next_cursor",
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
    "ListEventsResponse",
    "SearchEventHistoryResponse",
    "SearchEventHistoryResponseNextCursor",
    "SearchEventHistoryV2Response",
    "SearchEventHistoryV2ResponseNextCursor",
]
