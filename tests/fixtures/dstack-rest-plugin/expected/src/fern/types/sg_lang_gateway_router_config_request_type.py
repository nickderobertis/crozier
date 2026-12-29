

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SgLangGatewayRouterConfigRequestType(enum.StrEnum):
    """
    The router type enabled on this gateway.
    """

    SGLANG = "sglang"

    def visit(self, sglang: typing.Callable[[], T_Result]) -> T_Result:
        if self is SgLangGatewayRouterConfigRequestType.SGLANG:
            return sglang()
