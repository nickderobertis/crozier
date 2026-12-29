

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadValidationStatus(enum.StrEnum):
    PASSED = "passed"

    def visit(self, passed: typing.Callable[[], T_Result]) -> T_Result:
        if self is UploadValidationStatus.PASSED:
            return passed()
