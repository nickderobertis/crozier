

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CapabilitiesResponseContractVersion(enum.StrEnum):
    CONTEXT_V1 = "context.v1"

    def visit(self, context_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is CapabilitiesResponseContractVersion.CONTEXT_V1:
            return context_v1()
