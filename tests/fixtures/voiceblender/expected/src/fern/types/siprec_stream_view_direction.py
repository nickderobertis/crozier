

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SiprecStreamViewDirection(enum.StrEnum):
    """
    Negotiated media direction. Always recvonly or inactive: a recording server never transmits.
    """

    RECVONLY = "recvonly"
    INACTIVE = "inactive"

    def visit(self, recvonly: typing.Callable[[], T_Result], inactive: typing.Callable[[], T_Result]) -> T_Result:
        if self is SiprecStreamViewDirection.RECVONLY:
            return recvonly()
        if self is SiprecStreamViewDirection.INACTIVE:
            return inactive()
