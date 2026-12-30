

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VendingConsumerProtoTrustedGenomeHierarchySource(enum.StrEnum):
    """
    The source of this Trusted Genome hierarchy.
    """

    UNKNOWN_TRUSTED_GENOME_SOURCE = "UNKNOWN_TRUSTED_GENOME_SOURCE"
    TRUSTED_GENOME2 = "TRUSTED_GENOME_2"
    VALIDATED_DEVELOPER = "VALIDATED_DEVELOPER"
    DEVELOPER_PROVIDED = "DEVELOPER_PROVIDED"

    def visit(
        self,
        unknown_trusted_genome_source: typing.Callable[[], T_Result],
        trusted_genome2: typing.Callable[[], T_Result],
        validated_developer: typing.Callable[[], T_Result],
        developer_provided: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VendingConsumerProtoTrustedGenomeHierarchySource.UNKNOWN_TRUSTED_GENOME_SOURCE:
            return unknown_trusted_genome_source()
        if self is VendingConsumerProtoTrustedGenomeHierarchySource.TRUSTED_GENOME2:
            return trusted_genome2()
        if self is VendingConsumerProtoTrustedGenomeHierarchySource.VALIDATED_DEVELOPER:
            return validated_developer()
        if self is VendingConsumerProtoTrustedGenomeHierarchySource.DEVELOPER_PROVIDED:
            return developer_provided()
