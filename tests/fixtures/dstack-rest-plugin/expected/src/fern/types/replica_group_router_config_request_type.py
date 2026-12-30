

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReplicaGroupRouterConfigRequestType(enum.StrEnum):
    """
    The router implementation for this replica group. `sglang` runs the SGLang router and dstack syncs worker URLs to it. `dynamo` runs the NVIDIA Dynamo frontend, which discovers workers itself via etcd/NATS.
    """

    SGLANG = "sglang"
    DYNAMO = "dynamo"

    def visit(self, sglang: typing.Callable[[], T_Result], dynamo: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReplicaGroupRouterConfigRequestType.SGLANG:
            return sglang()
        if self is ReplicaGroupRouterConfigRequestType.DYNAMO:
            return dynamo()
