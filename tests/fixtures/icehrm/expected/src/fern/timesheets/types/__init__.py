



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_timesheets_direct_reports_request_status import GetTimesheetsDirectReportsRequestStatus
    from .get_timesheets_projects_response import GetTimesheetsProjectsResponse
    from .get_timesheets_request_status import GetTimesheetsRequestStatus
    from .get_timesheets_response import GetTimesheetsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetTimesheetsDirectReportsRequestStatus": ".get_timesheets_direct_reports_request_status",
    "GetTimesheetsProjectsResponse": ".get_timesheets_projects_response",
    "GetTimesheetsRequestStatus": ".get_timesheets_request_status",
    "GetTimesheetsResponse": ".get_timesheets_response",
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
    "GetTimesheetsDirectReportsRequestStatus",
    "GetTimesheetsProjectsResponse",
    "GetTimesheetsRequestStatus",
    "GetTimesheetsResponse",
]
