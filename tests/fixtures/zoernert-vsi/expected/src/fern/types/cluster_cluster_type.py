

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClusterClusterType(enum.StrEnum):
    LOGICAL = "logical"
    SHARDED = "sharded"
    REPLICATED = "replicated"

    def visit(
        self,
        logical: typing.Callable[[], T_Result],
        sharded: typing.Callable[[], T_Result],
        replicated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClusterClusterType.LOGICAL:
            return logical()
        if self is ClusterClusterType.SHARDED:
            return sharded()
        if self is ClusterClusterType.REPLICATED:
            return replicated()
