



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_leave_details_id_response import GetLeaveDetailsIdResponse
    from .get_leave_details_id_response_days_item import GetLeaveDetailsIdResponseDaysItem
    from .get_leave_details_id_response_days_item_leave_type import GetLeaveDetailsIdResponseDaysItemLeaveType
    from .get_leave_direct_reports_pending_response import GetLeaveDirectReportsPendingResponse
    from .get_leave_direct_reports_response import GetLeaveDirectReportsResponse
    from .leave_request_days_value import LeaveRequestDaysValue
    from .post_leave_id_approve_response import PostLeaveIdApproveResponse
    from .post_leave_id_reject_response import PostLeaveIdRejectResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetLeaveDetailsIdResponse": ".get_leave_details_id_response",
    "GetLeaveDetailsIdResponseDaysItem": ".get_leave_details_id_response_days_item",
    "GetLeaveDetailsIdResponseDaysItemLeaveType": ".get_leave_details_id_response_days_item_leave_type",
    "GetLeaveDirectReportsPendingResponse": ".get_leave_direct_reports_pending_response",
    "GetLeaveDirectReportsResponse": ".get_leave_direct_reports_response",
    "LeaveRequestDaysValue": ".leave_request_days_value",
    "PostLeaveIdApproveResponse": ".post_leave_id_approve_response",
    "PostLeaveIdRejectResponse": ".post_leave_id_reject_response",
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
    "GetLeaveDetailsIdResponse",
    "GetLeaveDetailsIdResponseDaysItem",
    "GetLeaveDetailsIdResponseDaysItemLeaveType",
    "GetLeaveDirectReportsPendingResponse",
    "GetLeaveDirectReportsResponse",
    "LeaveRequestDaysValue",
    "PostLeaveIdApproveResponse",
    "PostLeaveIdRejectResponse",
]
