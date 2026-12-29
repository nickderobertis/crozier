

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GatewayConfigurationRequestType(enum.StrEnum):
    GATEWAY = "gateway"

    def visit(self, gateway: typing.Callable[[], T_Result]) -> T_Result:
        if self is GatewayConfigurationRequestType.GATEWAY:
            return gateway()
