

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationOperationRecordStatus(enum.StrEnum):
    SUCCEEDED = "succeeded"

    def visit(self, succeeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationOperationRecordStatus.SUCCEEDED:
            return succeeded()
