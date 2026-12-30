

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftPhraseFacet(enum.StrEnum):
    EXPLICIT = "EXPLICIT"
    SUBJ = "SUBJ"
    DOBJ = "DOBJ"

    def visit(
        self,
        explicit: typing.Callable[[], T_Result],
        subj: typing.Callable[[], T_Result],
        dobj: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftPhraseFacet.EXPLICIT:
            return explicit()
        if self is NlpSaftPhraseFacet.SUBJ:
            return subj()
        if self is NlpSaftPhraseFacet.DOBJ:
            return dobj()
