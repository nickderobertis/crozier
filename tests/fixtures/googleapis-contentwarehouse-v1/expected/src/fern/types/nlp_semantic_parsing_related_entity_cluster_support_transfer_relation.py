

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingRelatedEntityClusterSupportTransferRelation(enum.StrEnum):
    """
    Denotes whether or not the related entity is derived from cluster support transfer.
    """

    NO_CLUSTER_SUPPORT = "NO_CLUSTER_SUPPORT"
    CLUSTER_SUPPORT = "CLUSTER_SUPPORT"

    def visit(
        self, no_cluster_support: typing.Callable[[], T_Result], cluster_support: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is NlpSemanticParsingRelatedEntityClusterSupportTransferRelation.NO_CLUSTER_SUPPORT:
            return no_cluster_support()
        if self is NlpSemanticParsingRelatedEntityClusterSupportTransferRelation.CLUSTER_SUPPORT:
            return cluster_support()
