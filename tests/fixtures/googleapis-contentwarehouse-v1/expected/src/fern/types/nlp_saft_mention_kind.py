

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftMentionKind(enum.StrEnum):
    UNSPECIFIED_KIND = "UNSPECIFIED_KIND"
    REFERENTIAL = "REFERENTIAL"
    ATTRIBUTIVE = "ATTRIBUTIVE"
    MODIFIER = "MODIFIER"

    def visit(
        self,
        unspecified_kind: typing.Callable[[], T_Result],
        referential: typing.Callable[[], T_Result],
        attributive: typing.Callable[[], T_Result],
        modifier: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftMentionKind.UNSPECIFIED_KIND:
            return unspecified_kind()
        if self is NlpSaftMentionKind.REFERENTIAL:
            return referential()
        if self is NlpSaftMentionKind.ATTRIBUTIVE:
            return attributive()
        if self is NlpSaftMentionKind.MODIFIER:
            return modifier()
