

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BaseEndpointDirection(enum.StrEnum):
    INGRESS = "INGRESS"
    EGRESS = "EGRESS"

    def visit(self, ingress: typing.Callable[[], T_Result], egress: typing.Callable[[], T_Result]) -> T_Result:
        if self is BaseEndpointDirection.INGRESS:
            return ingress()
        if self is BaseEndpointDirection.EGRESS:
            return egress()
