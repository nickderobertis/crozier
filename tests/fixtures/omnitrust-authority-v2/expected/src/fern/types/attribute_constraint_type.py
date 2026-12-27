

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeConstraintType(enum.StrEnum):
    REG_EXP = "regExp"
    RANGE = "range"
    DATE_TIME = "dateTime"
    JSON_SCHEMA = "jsonSchema"

    def visit(
        self,
        reg_exp: typing.Callable[[], T_Result],
        range: typing.Callable[[], T_Result],
        date_time: typing.Callable[[], T_Result],
        json_schema: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeConstraintType.REG_EXP:
            return reg_exp()
        if self is AttributeConstraintType.RANGE:
            return range()
        if self is AttributeConstraintType.DATE_TIME:
            return date_time()
        if self is AttributeConstraintType.JSON_SCHEMA:
            return json_schema()
