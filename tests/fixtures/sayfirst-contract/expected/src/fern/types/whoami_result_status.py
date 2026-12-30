

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WhoamiResultStatus(enum.StrEnum):
    ESTABLISHED = "established"
    UNKNOWN = "unknown"
    REFUSED = "refused"

    def visit(
        self,
        established: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        refused: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WhoamiResultStatus.ESTABLISHED:
            return established()
        if self is WhoamiResultStatus.UNKNOWN:
            return unknown()
        if self is WhoamiResultStatus.REFUSED:
            return refused()
