



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cloudsearch_debug_datasources_items_check_access_request_alt import (
        CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt,
    )
    from .cloudsearch_debug_datasources_items_check_access_request_xgafv import (
        CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv,
    )
    from .cloudsearch_debug_datasources_items_search_by_view_url_request_alt import (
        CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt,
    )
    from .cloudsearch_debug_datasources_items_search_by_view_url_request_xgafv import (
        CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv,
    )
    from .cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_alt import (
        CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt,
    )
    from .cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_xgafv import (
        CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv,
    )
    from .cloudsearch_debug_identitysources_unmappedids_list_request_alt import (
        CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt,
    )
    from .cloudsearch_debug_identitysources_unmappedids_list_request_resolution_status_code import (
        CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode,
    )
    from .cloudsearch_debug_identitysources_unmappedids_list_request_xgafv import (
        CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt": ".cloudsearch_debug_datasources_items_check_access_request_alt",
    "CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv": ".cloudsearch_debug_datasources_items_check_access_request_xgafv",
    "CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt": ".cloudsearch_debug_datasources_items_search_by_view_url_request_alt",
    "CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv": ".cloudsearch_debug_datasources_items_search_by_view_url_request_xgafv",
    "CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt": ".cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_alt",
    "CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv": ".cloudsearch_debug_identitysources_items_list_forunmappedidentity_request_xgafv",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt": ".cloudsearch_debug_identitysources_unmappedids_list_request_alt",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode": ".cloudsearch_debug_identitysources_unmappedids_list_request_resolution_status_code",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv": ".cloudsearch_debug_identitysources_unmappedids_list_request_xgafv",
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
    "CloudsearchDebugDatasourcesItemsCheckAccessRequestAlt",
    "CloudsearchDebugDatasourcesItemsCheckAccessRequestXgafv",
    "CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestAlt",
    "CloudsearchDebugDatasourcesItemsSearchByViewUrlRequestXgafv",
    "CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestAlt",
    "CloudsearchDebugIdentitysourcesItemsListForunmappedidentityRequestXgafv",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestAlt",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestResolutionStatusCode",
    "CloudsearchDebugIdentitysourcesUnmappedidsListRequestXgafv",
]
