

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PageServiceListRequestFilterExprType(enum.StrEnum):
    EXPR_TYPE_UNSPECIFIED = "EXPR_TYPE_UNSPECIFIED"
    AND = "AND"
    OR = "OR"

    def visit(
        self,
        expr_type_unspecified: typing.Callable[[], T_Result],
        and_: typing.Callable[[], T_Result],
        or_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PageServiceListRequestFilterExprType.EXPR_TYPE_UNSPECIFIED:
            return expr_type_unspecified()
        if self is PageServiceListRequestFilterExprType.AND:
            return and_()
        if self is PageServiceListRequestFilterExprType.OR:
            return or_()
