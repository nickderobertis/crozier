

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeFilterLogicOperator(enum.StrEnum):
    """
    The logic operator of the sub filter.
    """

    AND = "AND"
    OR = "OR"
    NOT = "NOT"

    def visit(
        self,
        and_: typing.Callable[[], T_Result],
        or_: typing.Callable[[], T_Result],
        not_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompositeFilterLogicOperator.AND:
            return and_()
        if self is CompositeFilterLogicOperator.OR:
            return or_()
        if self is CompositeFilterLogicOperator.NOT:
            return not_()
