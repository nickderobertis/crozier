

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatusEnum(enum.StrEnum):
    """
    * `SUCCESS` - Success
    * `PROCESSING` - Processing
    * `FAILED` - Failed
    """

    SUCCESS = "SUCCESS"
    PROCESSING = "PROCESSING"
    FAILED = "FAILED"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is StatusEnum.SUCCESS:
            return success()
        if self is StatusEnum.PROCESSING:
            return processing()
        if self is StatusEnum.FAILED:
            return failed()
