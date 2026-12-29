

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeOnBehalfOfIdentifierType(enum.StrEnum):
    OTHER = "Other"

    def visit(self, other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeOnBehalfOfIdentifierType.OTHER:
            return other()
