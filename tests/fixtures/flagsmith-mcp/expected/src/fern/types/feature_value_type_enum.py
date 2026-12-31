

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FeatureValueTypeEnum(enum.StrEnum):
    """
    * `integer` - integer
    * `string` - string
    * `boolean` - boolean
    """

    INTEGER = "integer"
    STRING = "string"
    BOOLEAN = "boolean"

    def visit(
        self,
        integer: typing.Callable[[], T_Result],
        string: typing.Callable[[], T_Result],
        boolean: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FeatureValueTypeEnum.INTEGER:
            return integer()
        if self is FeatureValueTypeEnum.STRING:
            return string()
        if self is FeatureValueTypeEnum.BOOLEAN:
            return boolean()
