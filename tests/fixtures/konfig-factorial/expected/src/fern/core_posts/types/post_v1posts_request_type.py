

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PostsRequestType(enum.StrEnum):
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
        if self is PostV1PostsRequestType.EVENT:
            return event()
        if self is PostV1PostsRequestType.ANNOUNCEMENT:
            return announcement()
        if self is PostV1PostsRequestType.FIRST_DAY:
            return first_day()
        if self is PostV1PostsRequestType.BIRTHDAY:
            return birthday()
        if self is PostV1PostsRequestType.WORKIVERSARY:
            return workiversary()
