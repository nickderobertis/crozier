

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DefinitionsSubReasons(enum.StrEnum):
    """
    The sub-reason for the service issue.
    """

    DAMAGED = "DAMAGED"
    DIFFERENT = "DIFFERENT"
    INCOMPLETE = "INCOMPLETE"
    OTHER = "OTHER"

    def visit(
        self,
        damaged: typing.Callable[[], T_Result],
        different: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DefinitionsSubReasons.DAMAGED:
            return damaged()
        if self is DefinitionsSubReasons.DIFFERENT:
            return different()
        if self is DefinitionsSubReasons.INCOMPLETE:
            return incomplete()
        if self is DefinitionsSubReasons.OTHER:
            return other()
