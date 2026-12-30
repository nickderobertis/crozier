

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityTypeDomain(enum.StrEnum):
    """
    A domain name for the set that this particular type belongs to.
    """

    UNSPECIFIED = "UNSPECIFIED"
    SAFT = "SAFT"
    SAFT_FINE = "SAFT_FINE"
    SAFT_FINE_MENTION = "SAFT_FINE_MENTION"
    COLLECTIONS = "COLLECTIONS"
    FREEBASE = "FREEBASE"
    FIGER = "FIGER"
    ISA = "ISA"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        saft: typing.Callable[[], T_Result],
        saft_fine: typing.Callable[[], T_Result],
        saft_fine_mention: typing.Callable[[], T_Result],
        collections: typing.Callable[[], T_Result],
        freebase: typing.Callable[[], T_Result],
        figer: typing.Callable[[], T_Result],
        isa: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityTypeDomain.UNSPECIFIED:
            return unspecified()
        if self is NlpSaftEntityTypeDomain.SAFT:
            return saft()
        if self is NlpSaftEntityTypeDomain.SAFT_FINE:
            return saft_fine()
        if self is NlpSaftEntityTypeDomain.SAFT_FINE_MENTION:
            return saft_fine_mention()
        if self is NlpSaftEntityTypeDomain.COLLECTIONS:
            return collections()
        if self is NlpSaftEntityTypeDomain.FREEBASE:
            return freebase()
        if self is NlpSaftEntityTypeDomain.FIGER:
            return figer()
        if self is NlpSaftEntityTypeDomain.ISA:
            return isa()
