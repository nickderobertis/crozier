



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cloudsearch_stats_get_index_request_alt import CloudsearchStatsGetIndexRequestAlt
    from .cloudsearch_stats_get_index_request_xgafv import CloudsearchStatsGetIndexRequestXgafv
    from .cloudsearch_stats_get_query_request_alt import CloudsearchStatsGetQueryRequestAlt
    from .cloudsearch_stats_get_query_request_xgafv import CloudsearchStatsGetQueryRequestXgafv
    from .cloudsearch_stats_get_searchapplication_request_alt import CloudsearchStatsGetSearchapplicationRequestAlt
    from .cloudsearch_stats_get_searchapplication_request_xgafv import CloudsearchStatsGetSearchapplicationRequestXgafv
    from .cloudsearch_stats_get_session_request_alt import CloudsearchStatsGetSessionRequestAlt
    from .cloudsearch_stats_get_session_request_xgafv import CloudsearchStatsGetSessionRequestXgafv
    from .cloudsearch_stats_get_user_request_alt import CloudsearchStatsGetUserRequestAlt
    from .cloudsearch_stats_get_user_request_xgafv import CloudsearchStatsGetUserRequestXgafv
    from .cloudsearch_stats_index_datasources_get_request_alt import CloudsearchStatsIndexDatasourcesGetRequestAlt
    from .cloudsearch_stats_index_datasources_get_request_xgafv import CloudsearchStatsIndexDatasourcesGetRequestXgafv
    from .cloudsearch_stats_query_searchapplications_get_request_alt import (
        CloudsearchStatsQuerySearchapplicationsGetRequestAlt,
    )
    from .cloudsearch_stats_query_searchapplications_get_request_xgafv import (
        CloudsearchStatsQuerySearchapplicationsGetRequestXgafv,
    )
    from .cloudsearch_stats_session_searchapplications_get_request_alt import (
        CloudsearchStatsSessionSearchapplicationsGetRequestAlt,
    )
    from .cloudsearch_stats_session_searchapplications_get_request_xgafv import (
        CloudsearchStatsSessionSearchapplicationsGetRequestXgafv,
    )
    from .cloudsearch_stats_user_searchapplications_get_request_alt import (
        CloudsearchStatsUserSearchapplicationsGetRequestAlt,
    )
    from .cloudsearch_stats_user_searchapplications_get_request_xgafv import (
        CloudsearchStatsUserSearchapplicationsGetRequestXgafv,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchStatsGetIndexRequestAlt": ".cloudsearch_stats_get_index_request_alt",
    "CloudsearchStatsGetIndexRequestXgafv": ".cloudsearch_stats_get_index_request_xgafv",
    "CloudsearchStatsGetQueryRequestAlt": ".cloudsearch_stats_get_query_request_alt",
    "CloudsearchStatsGetQueryRequestXgafv": ".cloudsearch_stats_get_query_request_xgafv",
    "CloudsearchStatsGetSearchapplicationRequestAlt": ".cloudsearch_stats_get_searchapplication_request_alt",
    "CloudsearchStatsGetSearchapplicationRequestXgafv": ".cloudsearch_stats_get_searchapplication_request_xgafv",
    "CloudsearchStatsGetSessionRequestAlt": ".cloudsearch_stats_get_session_request_alt",
    "CloudsearchStatsGetSessionRequestXgafv": ".cloudsearch_stats_get_session_request_xgafv",
    "CloudsearchStatsGetUserRequestAlt": ".cloudsearch_stats_get_user_request_alt",
    "CloudsearchStatsGetUserRequestXgafv": ".cloudsearch_stats_get_user_request_xgafv",
    "CloudsearchStatsIndexDatasourcesGetRequestAlt": ".cloudsearch_stats_index_datasources_get_request_alt",
    "CloudsearchStatsIndexDatasourcesGetRequestXgafv": ".cloudsearch_stats_index_datasources_get_request_xgafv",
    "CloudsearchStatsQuerySearchapplicationsGetRequestAlt": ".cloudsearch_stats_query_searchapplications_get_request_alt",
    "CloudsearchStatsQuerySearchapplicationsGetRequestXgafv": ".cloudsearch_stats_query_searchapplications_get_request_xgafv",
    "CloudsearchStatsSessionSearchapplicationsGetRequestAlt": ".cloudsearch_stats_session_searchapplications_get_request_alt",
    "CloudsearchStatsSessionSearchapplicationsGetRequestXgafv": ".cloudsearch_stats_session_searchapplications_get_request_xgafv",
    "CloudsearchStatsUserSearchapplicationsGetRequestAlt": ".cloudsearch_stats_user_searchapplications_get_request_alt",
    "CloudsearchStatsUserSearchapplicationsGetRequestXgafv": ".cloudsearch_stats_user_searchapplications_get_request_xgafv",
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
    "CloudsearchStatsGetIndexRequestAlt",
    "CloudsearchStatsGetIndexRequestXgafv",
    "CloudsearchStatsGetQueryRequestAlt",
    "CloudsearchStatsGetQueryRequestXgafv",
    "CloudsearchStatsGetSearchapplicationRequestAlt",
    "CloudsearchStatsGetSearchapplicationRequestXgafv",
    "CloudsearchStatsGetSessionRequestAlt",
    "CloudsearchStatsGetSessionRequestXgafv",
    "CloudsearchStatsGetUserRequestAlt",
    "CloudsearchStatsGetUserRequestXgafv",
    "CloudsearchStatsIndexDatasourcesGetRequestAlt",
    "CloudsearchStatsIndexDatasourcesGetRequestXgafv",
    "CloudsearchStatsQuerySearchapplicationsGetRequestAlt",
    "CloudsearchStatsQuerySearchapplicationsGetRequestXgafv",
    "CloudsearchStatsSessionSearchapplicationsGetRequestAlt",
    "CloudsearchStatsSessionSearchapplicationsGetRequestXgafv",
    "CloudsearchStatsUserSearchapplicationsGetRequestAlt",
    "CloudsearchStatsUserSearchapplicationsGetRequestXgafv",
]
