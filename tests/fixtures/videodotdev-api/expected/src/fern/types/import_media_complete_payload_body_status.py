

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportMediaCompletePayloadBodyStatus(enum.StrEnum):
    COMPLETE = "complete"

    def visit(self, complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImportMediaCompletePayloadBodyStatus.COMPLETE:
            return complete()
