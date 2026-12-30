

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsDeviceSelectionLogLogDataSource(enum.StrEnum):
    """
    Indicates which library populated the device_selection_log for this query.
    """

    UNKNOWN = "UNKNOWN"
    MEDIA_FOCUS_SELECTOR = "MEDIA_FOCUS_SELECTOR"
    LUMOS_DEVICE_TARGETING_LIBRARY = "LUMOS_DEVICE_TARGETING_LIBRARY"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        media_focus_selector: typing.Callable[[], T_Result],
        lumos_device_targeting_library: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsDeviceSelectionLogLogDataSource.UNKNOWN:
            return unknown()
        if self is AssistantLogsDeviceSelectionLogLogDataSource.MEDIA_FOCUS_SELECTOR:
            return media_focus_selector()
        if self is AssistantLogsDeviceSelectionLogLogDataSource.LUMOS_DEVICE_TARGETING_LIBRARY:
            return lumos_device_targeting_library()
