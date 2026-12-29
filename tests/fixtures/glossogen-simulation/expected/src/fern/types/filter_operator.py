

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FilterOperator(enum.StrEnum):
    """
    How a filter compares a dimension cell against the values it carries.
    """

    IN = "in"
    NOT_IN = "not_in"
    CONTAINS = "contains"
    IS_EMPTY = "is_empty"
    IS_NOT_EMPTY = "is_not_empty"
    GTE = "gte"
    LTE = "lte"

    def visit(
        self,
        in_: typing.Callable[[], T_Result],
        not_in: typing.Callable[[], T_Result],
        contains: typing.Callable[[], T_Result],
        is_empty: typing.Callable[[], T_Result],
        is_not_empty: typing.Callable[[], T_Result],
        gte: typing.Callable[[], T_Result],
        lte: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FilterOperator.IN:
            return in_()
        if self is FilterOperator.NOT_IN:
            return not_in()
        if self is FilterOperator.CONTAINS:
            return contains()
        if self is FilterOperator.IS_EMPTY:
            return is_empty()
        if self is FilterOperator.IS_NOT_EMPTY:
            return is_not_empty()
        if self is FilterOperator.GTE:
            return gte()
        if self is FilterOperator.LTE:
            return lte()
