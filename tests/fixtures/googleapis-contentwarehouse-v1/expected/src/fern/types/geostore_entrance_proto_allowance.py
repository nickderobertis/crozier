

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreEntranceProtoAllowance(enum.StrEnum):
    ENTER_AND_EXIT = "ENTER_AND_EXIT"
    ENTER_ONLY = "ENTER_ONLY"
    EXIT_ONLY = "EXIT_ONLY"

    def visit(
        self,
        enter_and_exit: typing.Callable[[], T_Result],
        enter_only: typing.Callable[[], T_Result],
        exit_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreEntranceProtoAllowance.ENTER_AND_EXIT:
            return enter_and_exit()
        if self is GeostoreEntranceProtoAllowance.ENTER_ONLY:
            return enter_only()
        if self is GeostoreEntranceProtoAllowance.EXIT_ONLY:
            return exit_only()
