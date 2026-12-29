

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubReasons(enum.StrEnum):
    """
    The sub-reason for the product issue.
    """

    DAMAGED = "DAMAGED"
    DIFFERENT = "DIFFERENT"
    MISSING_PARTS = "MISSING_PARTS"
    OTHER = "OTHER"

    def visit(
        self,
        damaged: typing.Callable[[], T_Result],
        different: typing.Callable[[], T_Result],
        missing_parts: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubReasons.DAMAGED:
            return damaged()
        if self is SubReasons.DIFFERENT:
            return different()
        if self is SubReasons.MISSING_PARTS:
            return missing_parts()
        if self is SubReasons.OTHER:
            return other()
