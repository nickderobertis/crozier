

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BudgetScope(enum.StrEnum):
    CLUSTER = "cluster"
    NODE_TYPE = "node-type"
    NODE = "node"

    def visit(
        self,
        cluster: typing.Callable[[], T_Result],
        node_type: typing.Callable[[], T_Result],
        node: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BudgetScope.CLUSTER:
            return cluster()
        if self is BudgetScope.NODE_TYPE:
            return node_type()
        if self is BudgetScope.NODE:
            return node()
