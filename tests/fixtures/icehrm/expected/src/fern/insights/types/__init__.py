



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_insights_attendance_monthly_pattern_period_request_period import (
        GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod,
    )
    from .get_insights_attendance_summary_period_request_period import GetInsightsAttendanceSummaryPeriodRequestPeriod
    from .get_insights_attendance_weekly_pattern_period_request_period import (
        GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod,
    )
    from .get_insights_leave_by_department_period_request_period import GetInsightsLeaveByDepartmentPeriodRequestPeriod
    from .get_insights_leave_monthly_pattern_period_request_period import (
        GetInsightsLeaveMonthlyPatternPeriodRequestPeriod,
    )
    from .get_insights_leave_summary_period_request_period import GetInsightsLeaveSummaryPeriodRequestPeriod
    from .get_insights_leave_type_distribution_period_request_period import (
        GetInsightsLeaveTypeDistributionPeriodRequestPeriod,
    )
    from .get_insights_leave_weekly_pattern_period_request_period import (
        GetInsightsLeaveWeeklyPatternPeriodRequestPeriod,
    )
    from .get_insights_timesheet_monthly_pattern_period_request_period import (
        GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod,
    )
    from .get_insights_timesheet_summary_period_request_period import GetInsightsTimesheetSummaryPeriodRequestPeriod
    from .get_insights_timesheet_weekly_pattern_period_request_period import (
        GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod": ".get_insights_attendance_monthly_pattern_period_request_period",
    "GetInsightsAttendanceSummaryPeriodRequestPeriod": ".get_insights_attendance_summary_period_request_period",
    "GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod": ".get_insights_attendance_weekly_pattern_period_request_period",
    "GetInsightsLeaveByDepartmentPeriodRequestPeriod": ".get_insights_leave_by_department_period_request_period",
    "GetInsightsLeaveMonthlyPatternPeriodRequestPeriod": ".get_insights_leave_monthly_pattern_period_request_period",
    "GetInsightsLeaveSummaryPeriodRequestPeriod": ".get_insights_leave_summary_period_request_period",
    "GetInsightsLeaveTypeDistributionPeriodRequestPeriod": ".get_insights_leave_type_distribution_period_request_period",
    "GetInsightsLeaveWeeklyPatternPeriodRequestPeriod": ".get_insights_leave_weekly_pattern_period_request_period",
    "GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod": ".get_insights_timesheet_monthly_pattern_period_request_period",
    "GetInsightsTimesheetSummaryPeriodRequestPeriod": ".get_insights_timesheet_summary_period_request_period",
    "GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod": ".get_insights_timesheet_weekly_pattern_period_request_period",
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
    "GetInsightsAttendanceMonthlyPatternPeriodRequestPeriod",
    "GetInsightsAttendanceSummaryPeriodRequestPeriod",
    "GetInsightsAttendanceWeeklyPatternPeriodRequestPeriod",
    "GetInsightsLeaveByDepartmentPeriodRequestPeriod",
    "GetInsightsLeaveMonthlyPatternPeriodRequestPeriod",
    "GetInsightsLeaveSummaryPeriodRequestPeriod",
    "GetInsightsLeaveTypeDistributionPeriodRequestPeriod",
    "GetInsightsLeaveWeeklyPatternPeriodRequestPeriod",
    "GetInsightsTimesheetMonthlyPatternPeriodRequestPeriod",
    "GetInsightsTimesheetSummaryPeriodRequestPeriod",
    "GetInsightsTimesheetWeeklyPatternPeriodRequestPeriod",
]
