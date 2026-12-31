

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CurrentUserCalendarSettingsPatchRequestTimeFormat(enum.StrEnum):
    AUTO = "auto"
    TWELVE_H = "12h"
    TWENTY_FOUR_H = "24h"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        twelve_h: typing.Callable[[], T_Result],
        twenty_four_h: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CurrentUserCalendarSettingsPatchRequestTimeFormat.AUTO:
            return auto()
        if self is CurrentUserCalendarSettingsPatchRequestTimeFormat.TWELVE_H:
            return twelve_h()
        if self is CurrentUserCalendarSettingsPatchRequestTimeFormat.TWENTY_FOUR_H:
            return twenty_four_h()
