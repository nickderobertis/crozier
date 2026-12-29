

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterConfigType(enum.StrEnum):
    """
    Cluster type
    """

    STATIC = "static"
    STRICT_DNS = "strict_dns"
    LOGICAL_DNS = "logical_dns"
    EDS = "eds"

    def visit(
        self,
        static: typing.Callable[[], T_Result],
        strict_dns: typing.Callable[[], T_Result],
        logical_dns: typing.Callable[[], T_Result],
        eds: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterConfigType.STATIC:
            return static()
        if self is ClusterConfigType.STRICT_DNS:
            return strict_dns()
        if self is ClusterConfigType.LOGICAL_DNS:
            return logical_dns()
        if self is ClusterConfigType.EDS:
            return eds()
