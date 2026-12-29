

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesRequestWidgetTypeListItem(enum.StrEnum):
    TIMESERIES = "timeseries"
    LATEST = "latest"
    CONTROL = "control"
    ALARM = "alarm"
    STATIC = "static"

    def visit(
        self,
        timeseries: typing.Callable[[], T_Result],
        latest: typing.Callable[[], T_Result],
        control: typing.Callable[[], T_Result],
        alarm: typing.Callable[[], T_Result],
        static: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetBundleWidgetTypesRequestWidgetTypeListItem.TIMESERIES:
            return timeseries()
        if self is GetBundleWidgetTypesRequestWidgetTypeListItem.LATEST:
            return latest()
        if self is GetBundleWidgetTypesRequestWidgetTypeListItem.CONTROL:
            return control()
        if self is GetBundleWidgetTypesRequestWidgetTypeListItem.ALARM:
            return alarm()
        if self is GetBundleWidgetTypesRequestWidgetTypeListItem.STATIC:
            return static()
