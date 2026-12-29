

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeOperator(enum.StrEnum):
    """
    The operator that can act on the attribute.
    """

    EQUAL_TO = "="
    INTERSECT = "INTERSECT"
    IN = "IN"

    def visit(
        self,
        equal_to: typing.Callable[[], T_Result],
        intersect: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeOperator.EQUAL_TO:
            return equal_to()
        if self is AttributeOperator.INTERSECT:
            return intersect()
        if self is AttributeOperator.IN:
            return in_()
