



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cloudsearch_query_remove_activity_request_alt import CloudsearchQueryRemoveActivityRequestAlt
    from .cloudsearch_query_remove_activity_request_xgafv import CloudsearchQueryRemoveActivityRequestXgafv
    from .cloudsearch_query_search_request_alt import CloudsearchQuerySearchRequestAlt
    from .cloudsearch_query_search_request_xgafv import CloudsearchQuerySearchRequestXgafv
    from .cloudsearch_query_sources_list_request_alt import CloudsearchQuerySourcesListRequestAlt
    from .cloudsearch_query_sources_list_request_xgafv import CloudsearchQuerySourcesListRequestXgafv
    from .cloudsearch_query_suggest_request_alt import CloudsearchQuerySuggestRequestAlt
    from .cloudsearch_query_suggest_request_xgafv import CloudsearchQuerySuggestRequestXgafv
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchQueryRemoveActivityRequestAlt": ".cloudsearch_query_remove_activity_request_alt",
    "CloudsearchQueryRemoveActivityRequestXgafv": ".cloudsearch_query_remove_activity_request_xgafv",
    "CloudsearchQuerySearchRequestAlt": ".cloudsearch_query_search_request_alt",
    "CloudsearchQuerySearchRequestXgafv": ".cloudsearch_query_search_request_xgafv",
    "CloudsearchQuerySourcesListRequestAlt": ".cloudsearch_query_sources_list_request_alt",
    "CloudsearchQuerySourcesListRequestXgafv": ".cloudsearch_query_sources_list_request_xgafv",
    "CloudsearchQuerySuggestRequestAlt": ".cloudsearch_query_suggest_request_alt",
    "CloudsearchQuerySuggestRequestXgafv": ".cloudsearch_query_suggest_request_xgafv",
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
    "CloudsearchQueryRemoveActivityRequestAlt",
    "CloudsearchQueryRemoveActivityRequestXgafv",
    "CloudsearchQuerySearchRequestAlt",
    "CloudsearchQuerySearchRequestXgafv",
    "CloudsearchQuerySourcesListRequestAlt",
    "CloudsearchQuerySourcesListRequestXgafv",
    "CloudsearchQuerySuggestRequestAlt",
    "CloudsearchQuerySuggestRequestXgafv",
]
