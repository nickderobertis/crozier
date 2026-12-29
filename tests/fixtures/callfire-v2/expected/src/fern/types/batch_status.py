

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchStatus(enum.StrEnum):
    """
    A status of batch (NEW, VALIDATING, ERRORS, SOURCE_ERROR, ACTIVE). NEW - batch is queued for validation; VALIDATING - batch is currently validating; ERRORS - batch is processed, some validation errors occurred; SOURCE_ERROR - if contact source is contact list in CallFire system and it has an error; ACTIVE - batch is processed and ready
    """

    NEW = "NEW"
    VALIDATING = "VALIDATING"
    ERRORS = "ERRORS"
    SOURCE_ERROR = "SOURCE_ERROR"
    ACTIVE = "ACTIVE"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        validating: typing.Callable[[], T_Result],
        errors: typing.Callable[[], T_Result],
        source_error: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchStatus.NEW:
            return new()
        if self is BatchStatus.VALIDATING:
            return validating()
        if self is BatchStatus.ERRORS:
            return errors()
        if self is BatchStatus.SOURCE_ERROR:
            return source_error()
        if self is BatchStatus.ACTIVE:
            return active()
