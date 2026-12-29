

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesInfosRequestWidgetTypeListItem(enum.StrEnum):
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
        if self is GetBundleWidgetTypesInfosRequestWidgetTypeListItem.TIMESERIES:
            return timeseries()
        if self is GetBundleWidgetTypesInfosRequestWidgetTypeListItem.LATEST:
            return latest()
        if self is GetBundleWidgetTypesInfosRequestWidgetTypeListItem.CONTROL:
            return control()
        if self is GetBundleWidgetTypesInfosRequestWidgetTypeListItem.ALARM:
            return alarm()
        if self is GetBundleWidgetTypesInfosRequestWidgetTypeListItem.STATIC:
            return static()
