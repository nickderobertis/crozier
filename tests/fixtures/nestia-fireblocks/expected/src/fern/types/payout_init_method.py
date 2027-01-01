

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PayoutInitMethod(enum.StrEnum):
    FILE = "FILE"
    API = "API"

    def visit(self, file: typing.Callable[[], T_Result], api: typing.Callable[[], T_Result]) -> T_Result:
        if self is PayoutInitMethod.FILE:
            return file()
        if self is PayoutInitMethod.API:
            return api()
