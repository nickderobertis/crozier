



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .memories_batch_delete_response import MemoriesBatchDeleteResponse
    from .memories_batch_update_request_memories_item import MemoriesBatchUpdateRequestMemoriesItem
    from .memories_batch_update_response import MemoriesBatchUpdateResponse
    from .memories_create_response_item import MemoriesCreateResponseItem
    from .memories_create_response_item_data import MemoriesCreateResponseItemData
    from .memories_create_response_item_event import MemoriesCreateResponseItemEvent
    from .memories_delete_response import MemoriesDeleteResponse
    from .memories_history_list_response_item import MemoriesHistoryListResponseItem
    from .memories_history_list_response_item_event import MemoriesHistoryListResponseItemEvent
    from .memories_history_list_response_item_input_item import MemoriesHistoryListResponseItemInputItem
    from .memories_history_list_response_item_input_item_role import MemoriesHistoryListResponseItemInputItemRole
    from .memories_list_response_item import MemoriesListResponseItem
    from .memories_list_response_item_input_item import MemoriesListResponseItemInputItem
    from .memories_list_v2response_item import MemoriesListV2ResponseItem
    from .memories_read_response import MemoriesReadResponse
    from .memories_search_create_response_item import MemoriesSearchCreateResponseItem
    from .memories_search_v2response_item import MemoriesSearchV2ResponseItem
    from .memories_update_response import MemoriesUpdateResponse
    from .memory_input_custom_categories import MemoryInputCustomCategories
    from .memory_input_metadata import MemoryInputMetadata
    from .memory_search_input_metadata import MemorySearchInputMetadata
    from .memory_search_input_v2filters import MemorySearchInputV2Filters
_dynamic_imports: typing.Dict[str, str] = {
    "MemoriesBatchDeleteResponse": ".memories_batch_delete_response",
    "MemoriesBatchUpdateRequestMemoriesItem": ".memories_batch_update_request_memories_item",
    "MemoriesBatchUpdateResponse": ".memories_batch_update_response",
    "MemoriesCreateResponseItem": ".memories_create_response_item",
    "MemoriesCreateResponseItemData": ".memories_create_response_item_data",
    "MemoriesCreateResponseItemEvent": ".memories_create_response_item_event",
    "MemoriesDeleteResponse": ".memories_delete_response",
    "MemoriesHistoryListResponseItem": ".memories_history_list_response_item",
    "MemoriesHistoryListResponseItemEvent": ".memories_history_list_response_item_event",
    "MemoriesHistoryListResponseItemInputItem": ".memories_history_list_response_item_input_item",
    "MemoriesHistoryListResponseItemInputItemRole": ".memories_history_list_response_item_input_item_role",
    "MemoriesListResponseItem": ".memories_list_response_item",
    "MemoriesListResponseItemInputItem": ".memories_list_response_item_input_item",
    "MemoriesListV2ResponseItem": ".memories_list_v2response_item",
    "MemoriesReadResponse": ".memories_read_response",
    "MemoriesSearchCreateResponseItem": ".memories_search_create_response_item",
    "MemoriesSearchV2ResponseItem": ".memories_search_v2response_item",
    "MemoriesUpdateResponse": ".memories_update_response",
    "MemoryInputCustomCategories": ".memory_input_custom_categories",
    "MemoryInputMetadata": ".memory_input_metadata",
    "MemorySearchInputMetadata": ".memory_search_input_metadata",
    "MemorySearchInputV2Filters": ".memory_search_input_v2filters",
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
    "MemoriesBatchDeleteResponse",
    "MemoriesBatchUpdateRequestMemoriesItem",
    "MemoriesBatchUpdateResponse",
    "MemoriesCreateResponseItem",
    "MemoriesCreateResponseItemData",
    "MemoriesCreateResponseItemEvent",
    "MemoriesDeleteResponse",
    "MemoriesHistoryListResponseItem",
    "MemoriesHistoryListResponseItemEvent",
    "MemoriesHistoryListResponseItemInputItem",
    "MemoriesHistoryListResponseItemInputItemRole",
    "MemoriesListResponseItem",
    "MemoriesListResponseItemInputItem",
    "MemoriesListV2ResponseItem",
    "MemoriesReadResponse",
    "MemoriesSearchCreateResponseItem",
    "MemoriesSearchV2ResponseItem",
    "MemoriesUpdateResponse",
    "MemoryInputCustomCategories",
    "MemoryInputMetadata",
    "MemorySearchInputMetadata",
    "MemorySearchInputV2Filters",
]
