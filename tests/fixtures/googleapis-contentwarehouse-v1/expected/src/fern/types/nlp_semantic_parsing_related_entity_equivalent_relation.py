

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingRelatedEntityEquivalentRelation(enum.StrEnum):
    """
    Whether or not the given mid is related to the other mid. Equivalent mids are usually mutually exclusive with other kinds of relations.
    """

    NO_EQUIVALENT = "NO_EQUIVALENT"
    EQUIVALENT = "EQUIVALENT"
    MUNIN_SYNONYM = "MUNIN_SYNONYM"

    def visit(
        self,
        no_equivalent: typing.Callable[[], T_Result],
        equivalent: typing.Callable[[], T_Result],
        munin_synonym: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingRelatedEntityEquivalentRelation.NO_EQUIVALENT:
            return no_equivalent()
        if self is NlpSemanticParsingRelatedEntityEquivalentRelation.EQUIVALENT:
            return equivalent()
        if self is NlpSemanticParsingRelatedEntityEquivalentRelation.MUNIN_SYNONYM:
            return munin_synonym()
