

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ConditionOperatorEnum(enum.StrEnum):
    """
    * `EQUAL` - Exactly Matches
    * `GREATER_THAN` - Greater than
    * `LESS_THAN` - Less than
    * `CONTAINS` - Contains
    * `GREATER_THAN_INCLUSIVE` - Greater than or equal to
    * `LESS_THAN_INCLUSIVE` - Less than or equal to
    * `NOT_CONTAINS` - Does not contain
    * `NOT_EQUAL` - Does not match
    * `REGEX` - Matches regex
    * `PERCENTAGE_SPLIT` - Percentage split
    * `MODULO` - Modulo Operation
    * `IS_SET` - Is set
    * `IS_NOT_SET` - Is not set
    * `IN` - In
    """

    EQUAL = "EQUAL"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    CONTAINS = "CONTAINS"
    GREATER_THAN_INCLUSIVE = "GREATER_THAN_INCLUSIVE"
    LESS_THAN_INCLUSIVE = "LESS_THAN_INCLUSIVE"
    NOT_CONTAINS = "NOT_CONTAINS"
    NOT_EQUAL = "NOT_EQUAL"
    REGEX = "REGEX"
    PERCENTAGE_SPLIT = "PERCENTAGE_SPLIT"
    MODULO = "MODULO"
    IS_SET = "IS_SET"
    IS_NOT_SET = "IS_NOT_SET"
    IN = "IN"

    def visit(
        self,
        equal: typing.Callable[[], T_Result],
        greater_than: typing.Callable[[], T_Result],
        less_than: typing.Callable[[], T_Result],
        contains: typing.Callable[[], T_Result],
        greater_than_inclusive: typing.Callable[[], T_Result],
        less_than_inclusive: typing.Callable[[], T_Result],
        not_contains: typing.Callable[[], T_Result],
        not_equal: typing.Callable[[], T_Result],
        regex: typing.Callable[[], T_Result],
        percentage_split: typing.Callable[[], T_Result],
        modulo: typing.Callable[[], T_Result],
        is_set: typing.Callable[[], T_Result],
        is_not_set: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ConditionOperatorEnum.EQUAL:
            return equal()
        if self is ConditionOperatorEnum.GREATER_THAN:
            return greater_than()
        if self is ConditionOperatorEnum.LESS_THAN:
            return less_than()
        if self is ConditionOperatorEnum.CONTAINS:
            return contains()
        if self is ConditionOperatorEnum.GREATER_THAN_INCLUSIVE:
            return greater_than_inclusive()
        if self is ConditionOperatorEnum.LESS_THAN_INCLUSIVE:
            return less_than_inclusive()
        if self is ConditionOperatorEnum.NOT_CONTAINS:
            return not_contains()
        if self is ConditionOperatorEnum.NOT_EQUAL:
            return not_equal()
        if self is ConditionOperatorEnum.REGEX:
            return regex()
        if self is ConditionOperatorEnum.PERCENTAGE_SPLIT:
            return percentage_split()
        if self is ConditionOperatorEnum.MODULO:
            return modulo()
        if self is ConditionOperatorEnum.IS_SET:
            return is_set()
        if self is ConditionOperatorEnum.IS_NOT_SET:
            return is_not_set()
        if self is ConditionOperatorEnum.IN:
            return in_()
