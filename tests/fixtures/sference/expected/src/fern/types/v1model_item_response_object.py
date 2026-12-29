

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V1ModelItemResponseObject(enum.StrEnum):
    MODEL = "model"

    def visit(self, model: typing.Callable[[], T_Result]) -> T_Result:
        if self is V1ModelItemResponseObject.MODEL:
            return model()
