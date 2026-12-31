

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionResultCorrelationSource(enum.StrEnum):
    """
    Who chose the bytes of correlation: the boundary that asked, or nobody. The daemon cannot prove a supplied value is an identifier; this marks its provenance.
    """

    BOUNDARY_SUPPLIED = "boundary_supplied"
    ABSENT = "absent"

    def visit(
        self, boundary_supplied: typing.Callable[[], T_Result], absent: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is DecisionResultCorrelationSource.BOUNDARY_SUPPLIED:
            return boundary_supplied()
        if self is DecisionResultCorrelationSource.ABSENT:
            return absent()
