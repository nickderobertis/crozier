

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeProtocolType(enum.StrEnum):
    """
    Spot set type `protocol`; Matches Items with the same Protocol as specified by this set.
    """

    PROTOCOL = "protocol"

    def visit(self, protocol: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeProtocolType.PROTOCOL:
            return protocol()
