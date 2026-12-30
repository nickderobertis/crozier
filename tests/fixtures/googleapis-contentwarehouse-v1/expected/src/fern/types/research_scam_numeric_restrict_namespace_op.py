

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScamNumericRestrictNamespaceOp(enum.StrEnum):
    """
    This MUST be specified for queries and must NOT be specified for database points.
    """

    OP_UNSPECIFIED = "OP_UNSPECIFIED"
    LESS = "LESS"
    LESS_EQUAL = "LESS_EQUAL"
    EQUAL = "EQUAL"
    GREATER_EQUAL = "GREATER_EQUAL"
    GREATER = "GREATER"
    NOT_EQUAL = "NOT_EQUAL"

    def visit(
        self,
        op_unspecified: typing.Callable[[], T_Result],
        less: typing.Callable[[], T_Result],
        less_equal: typing.Callable[[], T_Result],
        equal: typing.Callable[[], T_Result],
        greater_equal: typing.Callable[[], T_Result],
        greater: typing.Callable[[], T_Result],
        not_equal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScamNumericRestrictNamespaceOp.OP_UNSPECIFIED:
            return op_unspecified()
        if self is ResearchScamNumericRestrictNamespaceOp.LESS:
            return less()
        if self is ResearchScamNumericRestrictNamespaceOp.LESS_EQUAL:
            return less_equal()
        if self is ResearchScamNumericRestrictNamespaceOp.EQUAL:
            return equal()
        if self is ResearchScamNumericRestrictNamespaceOp.GREATER_EQUAL:
            return greater_equal()
        if self is ResearchScamNumericRestrictNamespaceOp.GREATER:
            return greater()
        if self is ResearchScamNumericRestrictNamespaceOp.NOT_EQUAL:
            return not_equal()
