

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster(enum.StrEnum):
    NO_CLUSTER = "NO_CLUSTER"
    CLUSTER_CHILD_OF = "CLUSTER_CHILD_OF"
    CLUSTER_PARENT_OF = "CLUSTER_PARENT_OF"

    def visit(
        self,
        no_cluster: typing.Callable[[], T_Result],
        cluster_child_of: typing.Callable[[], T_Result],
        cluster_parent_of: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster.NO_CLUSTER:
            return no_cluster()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster.CLUSTER_CHILD_OF:
            return cluster_child_of()
        if self is LogsSemanticInterpretationIntentQueryLinkKindFlagsCluster.CLUSTER_PARENT_OF:
            return cluster_parent_of()
