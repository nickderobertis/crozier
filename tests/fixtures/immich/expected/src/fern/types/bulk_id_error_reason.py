

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BulkIdErrorReason(enum.StrEnum):
    """
    Error reason
    """

    DUPLICATE = "duplicate"
    NO_PERMISSION = "no_permission"
    NOT_FOUND = "not_found"
    UNKNOWN = "unknown"
    VALIDATION = "validation"

    def visit(
        self,
        duplicate: typing.Callable[[], T_Result],
        no_permission: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        validation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BulkIdErrorReason.DUPLICATE:
            return duplicate()
        if self is BulkIdErrorReason.NO_PERMISSION:
            return no_permission()
        if self is BulkIdErrorReason.NOT_FOUND:
            return not_found()
        if self is BulkIdErrorReason.UNKNOWN:
            return unknown()
        if self is BulkIdErrorReason.VALIDATION:
            return validation()
