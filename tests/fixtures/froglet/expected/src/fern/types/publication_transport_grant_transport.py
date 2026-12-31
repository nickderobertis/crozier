

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicationTransportGrantTransport(enum.StrEnum):
    RELAY = "relay"

    def visit(self, relay: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicationTransportGrantTransport.RELAY:
            return relay()
