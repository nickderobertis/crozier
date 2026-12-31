

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateQuoteRequestKind(enum.StrEnum):
    CONFIDENTIAL_SERVICE = "confidential_service"

    def visit(self, confidential_service: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateQuoteRequestKind.CONFIDENTIAL_SERVICE:
            return confidential_service()
