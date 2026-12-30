

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QualityActionsCustomizedNotificationSurfaceType(enum.StrEnum):
    """
    Surface type for the notification
    """

    UNSPECIFIED = "UNSPECIFIED"
    PHONE = "PHONE"
    SMART_DISPLAY = "SMART_DISPLAY"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        smart_display: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is QualityActionsCustomizedNotificationSurfaceType.UNSPECIFIED:
            return unspecified()
        if self is QualityActionsCustomizedNotificationSurfaceType.PHONE:
            return phone()
        if self is QualityActionsCustomizedNotificationSurfaceType.SMART_DISPLAY:
            return smart_display()
