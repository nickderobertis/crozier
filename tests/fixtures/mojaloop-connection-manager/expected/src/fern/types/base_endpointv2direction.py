

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaseEndpointv2Direction(enum.StrEnum):
    INGRESS = "INGRESS"
    EGRESS = "EGRESS"

    def visit(self, ingress: typing.Callable[[], T_Result], egress: typing.Callable[[], T_Result]) -> T_Result:
        if self is BaseEndpointv2Direction.INGRESS:
            return ingress()
        if self is BaseEndpointv2Direction.EGRESS:
            return egress()
