

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne(enum.StrEnum):
    NULL = "null"

    def visit(self, null: typing.Callable[[], T_Result]) -> T_Result:
        if self is MapFunctionV0FunctionsFunctionIdMapPostRequestXSimcoreParentProjectUuidOne.NULL:
            return null()
