

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryUnwantedContentHideReason(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    NCEI = "NCEI"

    def visit(self, unknown: typing.Callable[[], T_Result], ncei: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImageRepositoryUnwantedContentHideReason.UNKNOWN:
            return unknown()
        if self is ImageRepositoryUnwantedContentHideReason.NCEI:
            return ncei()
