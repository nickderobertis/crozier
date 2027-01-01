

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CurrentUserCalendarSettingsTimeFormat(enum.StrEnum):
    AUTO = "auto"
    TWELVE_H = "12h"
    TWENTY_FOUR_H = "24h"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        twelve_h: typing.Callable[[], T_Result],
        twenty_four_h: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CurrentUserCalendarSettingsTimeFormat.AUTO:
            return auto()
        if self is CurrentUserCalendarSettingsTimeFormat.TWELVE_H:
            return twelve_h()
        if self is CurrentUserCalendarSettingsTimeFormat.TWENTY_FOUR_H:
            return twenty_four_h()
