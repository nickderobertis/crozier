

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateQuoteRequestKind(enum.StrEnum):
    SERVICE = "service"

    def visit(self, service: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateQuoteRequestKind.SERVICE:
            return service()
