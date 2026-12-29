

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValueType(enum.StrEnum):
    """
    配置值类型枚举

    用于标识配置项在数据库和前端的类型。
    """

    STRING = "string"
    INT = "int"
    FLOAT = "float"
    BOOL = "bool"
    JSON = "json"
    ENUM = "enum"
    STRINGARRAY = "stringarray"
    ENUMARRAY = "enumarray"

    def visit(
        self,
        string: typing.Callable[[], T_Result],
        int_: typing.Callable[[], T_Result],
        float_: typing.Callable[[], T_Result],
        bool_: typing.Callable[[], T_Result],
        json: typing.Callable[[], T_Result],
        enum: typing.Callable[[], T_Result],
        stringarray: typing.Callable[[], T_Result],
        enumarray: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValueType.STRING:
            return string()
        if self is ValueType.INT:
            return int_()
        if self is ValueType.FLOAT:
            return float_()
        if self is ValueType.BOOL:
            return bool_()
        if self is ValueType.JSON:
            return json()
        if self is ValueType.ENUM:
            return enum()
        if self is ValueType.STRINGARRAY:
            return stringarray()
        if self is ValueType.ENUMARRAY:
            return enumarray()
