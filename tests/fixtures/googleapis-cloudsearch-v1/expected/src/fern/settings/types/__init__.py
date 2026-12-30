



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cloudsearch_settings_datasources_create_request_alt import CloudsearchSettingsDatasourcesCreateRequestAlt
    from .cloudsearch_settings_datasources_create_request_xgafv import CloudsearchSettingsDatasourcesCreateRequestXgafv
    from .cloudsearch_settings_datasources_list_request_alt import CloudsearchSettingsDatasourcesListRequestAlt
    from .cloudsearch_settings_datasources_list_request_xgafv import CloudsearchSettingsDatasourcesListRequestXgafv
    from .cloudsearch_settings_get_customer_request_alt import CloudsearchSettingsGetCustomerRequestAlt
    from .cloudsearch_settings_get_customer_request_xgafv import CloudsearchSettingsGetCustomerRequestXgafv
    from .cloudsearch_settings_searchapplications_create_request_alt import (
        CloudsearchSettingsSearchapplicationsCreateRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_create_request_xgafv import (
        CloudsearchSettingsSearchapplicationsCreateRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_delete_request_alt import (
        CloudsearchSettingsSearchapplicationsDeleteRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_delete_request_xgafv import (
        CloudsearchSettingsSearchapplicationsDeleteRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_get_request_alt import (
        CloudsearchSettingsSearchapplicationsGetRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_get_request_xgafv import (
        CloudsearchSettingsSearchapplicationsGetRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_list_request_alt import (
        CloudsearchSettingsSearchapplicationsListRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_list_request_xgafv import (
        CloudsearchSettingsSearchapplicationsListRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_patch_request_alt import (
        CloudsearchSettingsSearchapplicationsPatchRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_patch_request_xgafv import (
        CloudsearchSettingsSearchapplicationsPatchRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_reset_request_alt import (
        CloudsearchSettingsSearchapplicationsResetRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_reset_request_xgafv import (
        CloudsearchSettingsSearchapplicationsResetRequestXgafv,
    )
    from .cloudsearch_settings_searchapplications_update_request_alt import (
        CloudsearchSettingsSearchapplicationsUpdateRequestAlt,
    )
    from .cloudsearch_settings_searchapplications_update_request_xgafv import (
        CloudsearchSettingsSearchapplicationsUpdateRequestXgafv,
    )
    from .cloudsearch_settings_update_customer_request_alt import CloudsearchSettingsUpdateCustomerRequestAlt
    from .cloudsearch_settings_update_customer_request_xgafv import CloudsearchSettingsUpdateCustomerRequestXgafv
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchSettingsDatasourcesCreateRequestAlt": ".cloudsearch_settings_datasources_create_request_alt",
    "CloudsearchSettingsDatasourcesCreateRequestXgafv": ".cloudsearch_settings_datasources_create_request_xgafv",
    "CloudsearchSettingsDatasourcesListRequestAlt": ".cloudsearch_settings_datasources_list_request_alt",
    "CloudsearchSettingsDatasourcesListRequestXgafv": ".cloudsearch_settings_datasources_list_request_xgafv",
    "CloudsearchSettingsGetCustomerRequestAlt": ".cloudsearch_settings_get_customer_request_alt",
    "CloudsearchSettingsGetCustomerRequestXgafv": ".cloudsearch_settings_get_customer_request_xgafv",
    "CloudsearchSettingsSearchapplicationsCreateRequestAlt": ".cloudsearch_settings_searchapplications_create_request_alt",
    "CloudsearchSettingsSearchapplicationsCreateRequestXgafv": ".cloudsearch_settings_searchapplications_create_request_xgafv",
    "CloudsearchSettingsSearchapplicationsDeleteRequestAlt": ".cloudsearch_settings_searchapplications_delete_request_alt",
    "CloudsearchSettingsSearchapplicationsDeleteRequestXgafv": ".cloudsearch_settings_searchapplications_delete_request_xgafv",
    "CloudsearchSettingsSearchapplicationsGetRequestAlt": ".cloudsearch_settings_searchapplications_get_request_alt",
    "CloudsearchSettingsSearchapplicationsGetRequestXgafv": ".cloudsearch_settings_searchapplications_get_request_xgafv",
    "CloudsearchSettingsSearchapplicationsListRequestAlt": ".cloudsearch_settings_searchapplications_list_request_alt",
    "CloudsearchSettingsSearchapplicationsListRequestXgafv": ".cloudsearch_settings_searchapplications_list_request_xgafv",
    "CloudsearchSettingsSearchapplicationsPatchRequestAlt": ".cloudsearch_settings_searchapplications_patch_request_alt",
    "CloudsearchSettingsSearchapplicationsPatchRequestXgafv": ".cloudsearch_settings_searchapplications_patch_request_xgafv",
    "CloudsearchSettingsSearchapplicationsResetRequestAlt": ".cloudsearch_settings_searchapplications_reset_request_alt",
    "CloudsearchSettingsSearchapplicationsResetRequestXgafv": ".cloudsearch_settings_searchapplications_reset_request_xgafv",
    "CloudsearchSettingsSearchapplicationsUpdateRequestAlt": ".cloudsearch_settings_searchapplications_update_request_alt",
    "CloudsearchSettingsSearchapplicationsUpdateRequestXgafv": ".cloudsearch_settings_searchapplications_update_request_xgafv",
    "CloudsearchSettingsUpdateCustomerRequestAlt": ".cloudsearch_settings_update_customer_request_alt",
    "CloudsearchSettingsUpdateCustomerRequestXgafv": ".cloudsearch_settings_update_customer_request_xgafv",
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
    "CloudsearchSettingsDatasourcesCreateRequestAlt",
    "CloudsearchSettingsDatasourcesCreateRequestXgafv",
    "CloudsearchSettingsDatasourcesListRequestAlt",
    "CloudsearchSettingsDatasourcesListRequestXgafv",
    "CloudsearchSettingsGetCustomerRequestAlt",
    "CloudsearchSettingsGetCustomerRequestXgafv",
    "CloudsearchSettingsSearchapplicationsCreateRequestAlt",
    "CloudsearchSettingsSearchapplicationsCreateRequestXgafv",
    "CloudsearchSettingsSearchapplicationsDeleteRequestAlt",
    "CloudsearchSettingsSearchapplicationsDeleteRequestXgafv",
    "CloudsearchSettingsSearchapplicationsGetRequestAlt",
    "CloudsearchSettingsSearchapplicationsGetRequestXgafv",
    "CloudsearchSettingsSearchapplicationsListRequestAlt",
    "CloudsearchSettingsSearchapplicationsListRequestXgafv",
    "CloudsearchSettingsSearchapplicationsPatchRequestAlt",
    "CloudsearchSettingsSearchapplicationsPatchRequestXgafv",
    "CloudsearchSettingsSearchapplicationsResetRequestAlt",
    "CloudsearchSettingsSearchapplicationsResetRequestXgafv",
    "CloudsearchSettingsSearchapplicationsUpdateRequestAlt",
    "CloudsearchSettingsSearchapplicationsUpdateRequestXgafv",
    "CloudsearchSettingsUpdateCustomerRequestAlt",
    "CloudsearchSettingsUpdateCustomerRequestXgafv",
]
