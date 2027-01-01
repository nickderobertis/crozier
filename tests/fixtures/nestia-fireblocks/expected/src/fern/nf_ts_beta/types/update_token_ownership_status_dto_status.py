

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateTokenOwnershipStatusDtoStatus(enum.StrEnum):
    LISTED = "LISTED"
    ARCHIVED = "ARCHIVED"

    def visit(self, listed: typing.Callable[[], T_Result], archived: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateTokenOwnershipStatusDtoStatus.LISTED:
            return listed()
        if self is UpdateTokenOwnershipStatusDtoStatus.ARCHIVED:
            return archived()
