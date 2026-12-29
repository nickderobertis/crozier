

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PgContextCompatibilityCapabilitiesTargetVersion(enum.StrEnum):
    ZERO20 = "0.2.0"

    def visit(self, zero20: typing.Callable[[], T_Result]) -> T_Result:
        if self is PgContextCompatibilityCapabilitiesTargetVersion.ZERO20:
            return zero20()
