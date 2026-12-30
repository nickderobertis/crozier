

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShiftManagementState(enum.StrEnum):
    PUBLISHED_DRAFT = "published, draft"

    def visit(self, published_draft: typing.Callable[[], T_Result]) -> T_Result:
        if self is ShiftManagementState.PUBLISHED_DRAFT:
            return published_draft()
