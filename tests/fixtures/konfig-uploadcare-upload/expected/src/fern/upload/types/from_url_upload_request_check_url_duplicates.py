

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class FromUrlUploadRequestCheckUrlDuplicates(enum.StrEnum):
    """
    If set to "1", enables the `source_url` duplicates prevention.
    Specifically, if the `source_url` had already been fetched and uploaded previously,
    this request will return information about the already uploaded file.
    """

    ZERO = "0"
    ONE = "1"

    def visit(self, zero: typing.Callable[[], T_Result], one: typing.Callable[[], T_Result]) -> T_Result:
        if self is FromUrlUploadRequestCheckUrlDuplicates.ZERO:
            return zero()
        if self is FromUrlUploadRequestCheckUrlDuplicates.ONE:
            return one()
