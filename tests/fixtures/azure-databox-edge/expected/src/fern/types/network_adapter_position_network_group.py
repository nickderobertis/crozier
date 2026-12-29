

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NetworkAdapterPositionNetworkGroup(enum.StrEnum):
    """
    The network group.
    """

    NONE = "None"
    NON_RDMA = "NonRDMA"
    RDMA = "RDMA"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        non_rdma: typing.Callable[[], T_Result],
        rdma: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NetworkAdapterPositionNetworkGroup.NONE:
            return none()
        if self is NetworkAdapterPositionNetworkGroup.NON_RDMA:
            return non_rdma()
        if self is NetworkAdapterPositionNetworkGroup.RDMA:
            return rdma()
