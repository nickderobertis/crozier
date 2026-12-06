

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NwsNationalHqId(enum.StrEnum):
    """
    Three-letter identifier for NWS National HQ.
    """

    NWS = "NWS"

    def visit(self, nws: typing.Callable[[], T_Result]) -> T_Result:
        if self is NwsNationalHqId.NWS:
            return nws()
