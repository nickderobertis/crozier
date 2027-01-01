

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceVerificationResultStatus(enum.StrEnum):
    MATCHED = "matched"
    MISMATCHED = "mismatched"
    MISSING_IN_DESTINATION = "missing_in_destination"
    FETCH_ERROR = "fetch_error"

    def visit(
        self,
        matched: typing.Callable[[], T_Result],
        mismatched: typing.Callable[[], T_Result],
        missing_in_destination: typing.Callable[[], T_Result],
        fetch_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceVerificationResultStatus.MATCHED:
            return matched()
        if self is ResourceVerificationResultStatus.MISMATCHED:
            return mismatched()
        if self is ResourceVerificationResultStatus.MISSING_IN_DESTINATION:
            return missing_in_destination()
        if self is ResourceVerificationResultStatus.FETCH_ERROR:
            return fetch_error()
