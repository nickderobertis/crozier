

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionRecordAuthority(enum.StrEnum):
    AUTHORITATIVE = "authoritative"

    def visit(self, authoritative: typing.Callable[[], T_Result]) -> T_Result:
        if self is DecisionRecordAuthority.AUTHORITATIVE:
            return authoritative()
