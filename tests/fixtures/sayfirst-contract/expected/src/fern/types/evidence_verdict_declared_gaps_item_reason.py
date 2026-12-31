

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EvidenceVerdictDeclaredGapsItemReason(enum.StrEnum):
    DROPPED = "dropped"
    PURGED = "purged"
    TORN = "torn"
    UNFLUSHED = "unflushed"

    def visit(
        self,
        dropped: typing.Callable[[], T_Result],
        purged: typing.Callable[[], T_Result],
        torn: typing.Callable[[], T_Result],
        unflushed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EvidenceVerdictDeclaredGapsItemReason.DROPPED:
            return dropped()
        if self is EvidenceVerdictDeclaredGapsItemReason.PURGED:
            return purged()
        if self is EvidenceVerdictDeclaredGapsItemReason.TORN:
            return torn()
        if self is EvidenceVerdictDeclaredGapsItemReason.UNFLUSHED:
            return unflushed()
