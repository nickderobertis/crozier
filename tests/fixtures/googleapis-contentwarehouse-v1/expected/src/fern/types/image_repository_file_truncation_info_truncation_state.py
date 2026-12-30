

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryFileTruncationInfoTruncationState(enum.StrEnum):
    """
    Indicates whether the stored file is equal to the original file (COMPLETE), is only a prefix (TRUNCATED), or that we don't know (UNKNOWN, the default).
    """

    UNKNOWN = "UNKNOWN"
    COMPLETE = "COMPLETE"
    TRUNCATED = "TRUNCATED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        complete: typing.Callable[[], T_Result],
        truncated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryFileTruncationInfoTruncationState.UNKNOWN:
            return unknown()
        if self is ImageRepositoryFileTruncationInfoTruncationState.COMPLETE:
            return complete()
        if self is ImageRepositoryFileTruncationInfoTruncationState.TRUNCATED:
            return truncated()
