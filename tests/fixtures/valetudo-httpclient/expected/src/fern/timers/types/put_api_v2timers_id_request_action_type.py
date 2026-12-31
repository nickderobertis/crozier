

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2TimersIdRequestActionType(enum.StrEnum):
    FULL_CLEANUP = "full_cleanup"
    SEGMENT_CLEANUP = "segment_cleanup"

    def visit(
        self, full_cleanup: typing.Callable[[], T_Result], segment_cleanup: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is PutApiV2TimersIdRequestActionType.FULL_CLEANUP:
            return full_cleanup()
        if self is PutApiV2TimersIdRequestActionType.SEGMENT_CLEANUP:
            return segment_cleanup()
