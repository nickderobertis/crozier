

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledEventItemKind(enum.StrEnum):
    CHECK_BACK_LATER = "check_back_later"
    CRON_FIRE = "cron_fire"

    def visit(
        self, check_back_later: typing.Callable[[], T_Result], cron_fire: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ScheduledEventItemKind.CHECK_BACK_LATER:
            return check_back_later()
        if self is ScheduledEventItemKind.CRON_FIRE:
            return cron_fire()
