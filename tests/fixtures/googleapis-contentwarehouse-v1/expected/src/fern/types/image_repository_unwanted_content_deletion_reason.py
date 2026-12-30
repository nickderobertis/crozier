

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryUnwantedContentDeletionReason(enum.StrEnum):
    OTHER = "OTHER"
    CP = "CP"

    def visit(self, other: typing.Callable[[], T_Result], cp: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImageRepositoryUnwantedContentDeletionReason.OTHER:
            return other()
        if self is ImageRepositoryUnwantedContentDeletionReason.CP:
            return cp()
