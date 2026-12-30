

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class BrainContradictionDecideRequestStatus(enum.StrEnum):
    RESOLVED = "resolved"
    DISMISSED = "dismissed"

    def visit(self, resolved: typing.Callable[[], T_Result], dismissed: typing.Callable[[], T_Result]) -> T_Result:
        if self is BrainContradictionDecideRequestStatus.RESOLVED:
            return resolved()
        if self is BrainContradictionDecideRequestStatus.DISMISSED:
            return dismissed()
