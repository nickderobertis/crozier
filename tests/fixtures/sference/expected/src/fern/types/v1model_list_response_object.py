

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class V1ModelListResponseObject(enum.StrEnum):
    LIST = "list"

    def visit(self, list_: typing.Callable[[], T_Result]) -> T_Result:
        if self is V1ModelListResponseObject.LIST:
            return list_()
