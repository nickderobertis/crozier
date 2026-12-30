



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_projects_projectid_pickersets_response_item import GetProjectsProjectidPickersetsResponseItem
    from .get_projects_projectid_pickersets_response_item_subsets_item import (
        GetProjectsProjectidPickersetsResponseItemSubsetsItem,
    )
    from .get_projects_projectid_wordlists_type_request_type import GetProjectsProjectidWordlistsTypeRequestType
    from .put_projects_projectid_pages_pagename_reportbad_request_reason import (
        PutProjectsProjectidPagesPagenameReportbadRequestReason,
    )
    from .put_projects_projectid_pages_pagename_response import PutProjectsProjectidPagesPagenameResponse
    from .put_projects_projectid_validatetext_response import PutProjectsProjectidValidatetextResponse
    from .put_projects_projectid_wordcheck_response import PutProjectsProjectidWordcheckResponse
    from .put_projects_projectid_wordlists_type_request_type import PutProjectsProjectidWordlistsTypeRequestType
_dynamic_imports: typing.Dict[str, str] = {
    "GetProjectsProjectidPickersetsResponseItem": ".get_projects_projectid_pickersets_response_item",
    "GetProjectsProjectidPickersetsResponseItemSubsetsItem": ".get_projects_projectid_pickersets_response_item_subsets_item",
    "GetProjectsProjectidWordlistsTypeRequestType": ".get_projects_projectid_wordlists_type_request_type",
    "PutProjectsProjectidPagesPagenameReportbadRequestReason": ".put_projects_projectid_pages_pagename_reportbad_request_reason",
    "PutProjectsProjectidPagesPagenameResponse": ".put_projects_projectid_pages_pagename_response",
    "PutProjectsProjectidValidatetextResponse": ".put_projects_projectid_validatetext_response",
    "PutProjectsProjectidWordcheckResponse": ".put_projects_projectid_wordcheck_response",
    "PutProjectsProjectidWordlistsTypeRequestType": ".put_projects_projectid_wordlists_type_request_type",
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
    "GetProjectsProjectidPickersetsResponseItem",
    "GetProjectsProjectidPickersetsResponseItemSubsetsItem",
    "GetProjectsProjectidWordlistsTypeRequestType",
    "PutProjectsProjectidPagesPagenameReportbadRequestReason",
    "PutProjectsProjectidPagesPagenameResponse",
    "PutProjectsProjectidValidatetextResponse",
    "PutProjectsProjectidWordcheckResponse",
    "PutProjectsProjectidWordlistsTypeRequestType",
]
