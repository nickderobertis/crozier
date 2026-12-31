

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V1EnvironmentDocumentResponseSegmentConditionOperatorEnum(enum.StrEnum):
    EQUAL = "EQUAL"
    GREATER_THAN = "GREATER_THAN"
    LESS_THAN = "LESS_THAN"
    LESS_THAN_INCLUSIVE = "LESS_THAN_INCLUSIVE"
    CONTAINS = "CONTAINS"
    GREATER_THAN_INCLUSIVE = "GREATER_THAN_INCLUSIVE"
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
        less_than_inclusive: typing.Callable[[], T_Result],
        contains: typing.Callable[[], T_Result],
        greater_than_inclusive: typing.Callable[[], T_Result],
        not_contains: typing.Callable[[], T_Result],
        not_equal: typing.Callable[[], T_Result],
        regex: typing.Callable[[], T_Result],
        percentage_split: typing.Callable[[], T_Result],
        modulo: typing.Callable[[], T_Result],
        is_set: typing.Callable[[], T_Result],
        is_not_set: typing.Callable[[], T_Result],
        in_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.EQUAL:
            return equal()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.GREATER_THAN:
            return greater_than()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.LESS_THAN:
            return less_than()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.LESS_THAN_INCLUSIVE:
            return less_than_inclusive()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.CONTAINS:
            return contains()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.GREATER_THAN_INCLUSIVE:
            return greater_than_inclusive()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.NOT_CONTAINS:
            return not_contains()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.NOT_EQUAL:
            return not_equal()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.REGEX:
            return regex()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.PERCENTAGE_SPLIT:
            return percentage_split()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.MODULO:
            return modulo()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.IS_SET:
            return is_set()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.IS_NOT_SET:
            return is_not_set()
        if self is V1EnvironmentDocumentResponseSegmentConditionOperatorEnum.IN:
            return in_()
