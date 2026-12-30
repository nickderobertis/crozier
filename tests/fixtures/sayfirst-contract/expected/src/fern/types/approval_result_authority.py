

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApprovalResultAuthority(enum.StrEnum):
    AUTHORITATIVE = "authoritative"

    def visit(self, authoritative: typing.Callable[[], T_Result]) -> T_Result:
        if self is ApprovalResultAuthority.AUTHORITATIVE:
            return authoritative()
