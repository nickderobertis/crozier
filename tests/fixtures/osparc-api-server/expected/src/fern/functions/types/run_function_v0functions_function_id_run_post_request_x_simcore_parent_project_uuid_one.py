

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne(enum.StrEnum):
    NULL = "null"

    def visit(self, null: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunFunctionV0FunctionsFunctionIdRunPostRequestXSimcoreParentProjectUuidOne.NULL:
            return null()
