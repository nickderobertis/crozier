

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkAdapterRdmaStatus(enum.StrEnum):
    """
    Value indicating whether this adapter is RDMA capable.
    """

    INCAPABLE = "Incapable"
    CAPABLE = "Capable"

    def visit(self, incapable: typing.Callable[[], T_Result], capable: typing.Callable[[], T_Result]) -> T_Result:
        if self is NetworkAdapterRdmaStatus.INCAPABLE:
            return incapable()
        if self is NetworkAdapterRdmaStatus.CAPABLE:
            return capable()
