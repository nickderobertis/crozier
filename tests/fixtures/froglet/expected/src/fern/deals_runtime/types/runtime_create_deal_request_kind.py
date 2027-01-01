

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RuntimeCreateDealRequestKind(enum.StrEnum):
    CONFIDENTIAL_SERVICE = "confidential_service"

    def visit(self, confidential_service: typing.Callable[[], T_Result]) -> T_Result:
        if self is RuntimeCreateDealRequestKind.CONFIDENTIAL_SERVICE:
            return confidential_service()
