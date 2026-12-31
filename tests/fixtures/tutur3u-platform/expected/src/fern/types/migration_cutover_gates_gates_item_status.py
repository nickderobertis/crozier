

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MigrationCutoverGatesGatesItemStatus(enum.StrEnum):
    PASS = "pass"
    BLOCKED = "blocked"

    def visit(self, pass_: typing.Callable[[], T_Result], blocked: typing.Callable[[], T_Result]) -> T_Result:
        if self is MigrationCutoverGatesGatesItemStatus.PASS:
            return pass_()
        if self is MigrationCutoverGatesGatesItemStatus.BLOCKED:
            return blocked()
