

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class FromUrlUploadRequestSaveUrlDuplicates(enum.StrEnum):
    """
    Determines if the requested `source_url` should be kept in the history of
    fetched/uploaded URLs. If the value is not defined explicitly, it is set
    to the value of the `check_URL_duplicates` parameter.
    """

    ZERO = "0"
    ONE = "1"

    def visit(self, zero: typing.Callable[[], T_Result], one: typing.Callable[[], T_Result]) -> T_Result:
        if self is FromUrlUploadRequestSaveUrlDuplicates.ZERO:
            return zero()
        if self is FromUrlUploadRequestSaveUrlDuplicates.ONE:
            return one()
