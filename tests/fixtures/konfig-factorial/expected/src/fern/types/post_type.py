

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostType(enum.StrEnum):
    EVENT = "event"
    ANNOUNCEMENT = "announcement"
    FIRST_DAY = "first_day"
    BIRTHDAY = "birthday"
    WORKIVERSARY = "workiversary"

    def visit(
        self,
        event: typing.Callable[[], T_Result],
        announcement: typing.Callable[[], T_Result],
        first_day: typing.Callable[[], T_Result],
        birthday: typing.Callable[[], T_Result],
        workiversary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostType.EVENT:
            return event()
        if self is PostType.ANNOUNCEMENT:
            return announcement()
        if self is PostType.FIRST_DAY:
            return first_day()
        if self is PostType.BIRTHDAY:
            return birthday()
        if self is PostType.WORKIVERSARY:
            return workiversary()
