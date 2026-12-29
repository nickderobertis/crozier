

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class State(enum.StrEnum):
    UNDEF = "UNDEF"
    STARTING_UP = "STARTING_UP"
    ACTIVE = "ACTIVE"
    SHUTTING_DOWN = "SHUTTING_DOWN"

    def visit(
        self,
        undef: typing.Callable[[], T_Result],
        starting_up: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
        shutting_down: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is State.UNDEF:
            return undef()
        if self is State.STARTING_UP:
            return starting_up()
        if self is State.ACTIVE:
            return active()
        if self is State.SHUTTING_DOWN:
            return shutting_down()
