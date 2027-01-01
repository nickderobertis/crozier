

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnOceanBridgeDirection(enum.StrEnum):
    """
    Defines whether the device is forwarded to EnOcean or is an EnOcean device forwarded to the firmware
    """

    EGRESS = "egress"
    INGRESS = "ingress"

    def visit(self, egress: typing.Callable[[], T_Result], ingress: typing.Callable[[], T_Result]) -> T_Result:
        if self is EnOceanBridgeDirection.EGRESS:
            return egress()
        if self is EnOceanBridgeDirection.INGRESS:
            return ingress()
