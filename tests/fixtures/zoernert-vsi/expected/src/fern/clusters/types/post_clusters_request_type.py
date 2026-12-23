

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostClustersRequestType(enum.StrEnum):
    LOGICAL = "logical"
    SHARDED = "sharded"
    REPLICATED = "replicated"

    def visit(
        self,
        logical: typing.Callable[[], T_Result],
        sharded: typing.Callable[[], T_Result],
        replicated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostClustersRequestType.LOGICAL:
            return logical()
        if self is PostClustersRequestType.SHARDED:
            return sharded()
        if self is PostClustersRequestType.REPLICATED:
            return replicated()
