

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SetVersionCommandRequestVersionCommand(enum.StrEnum):
    UPGRADE = "upgrade"
    ROLLBACK = "rollback"

    def visit(self, upgrade: typing.Callable[[], T_Result], rollback: typing.Callable[[], T_Result]) -> T_Result:
        if self is SetVersionCommandRequestVersionCommand.UPGRADE:
            return upgrade()
        if self is SetVersionCommandRequestVersionCommand.ROLLBACK:
            return rollback()
