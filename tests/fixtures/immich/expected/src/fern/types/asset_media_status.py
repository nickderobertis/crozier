

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetMediaStatus(enum.StrEnum):
    """
    Upload status
    """

    CREATED = "created"
    DUPLICATE = "duplicate"

    def visit(self, created: typing.Callable[[], T_Result], duplicate: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssetMediaStatus.CREATED:
            return created()
        if self is AssetMediaStatus.DUPLICATE:
            return duplicate()
