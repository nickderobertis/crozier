

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetOrderBy(enum.StrEnum):
    """
    Asset sorting property
    """

    TAKEN_AT = "takenAt"
    CREATED_AT = "createdAt"

    def visit(self, taken_at: typing.Callable[[], T_Result], created_at: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssetOrderBy.TAKEN_AT:
            return taken_at()
        if self is AssetOrderBy.CREATED_AT:
            return created_at()
