

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus(enum.StrEnum):
    """
    The corpus of last full updates.
    """

    RAFFIA_WEBSEARCH = "RAFFIA_WEBSEARCH"
    RAFFIA_FASTPATH_DAILY = "RAFFIA_FASTPATH_DAILY"
    RAFFIA_FASTPATH_INSTANT = "RAFFIA_FASTPATH_INSTANT"
    DOCJOINS = "DOCJOINS"

    def visit(
        self,
        raffia_websearch: typing.Callable[[], T_Result],
        raffia_fastpath_daily: typing.Callable[[], T_Result],
        raffia_fastpath_instant: typing.Callable[[], T_Result],
        docjoins: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus.RAFFIA_WEBSEARCH:
            return raffia_websearch()
        if self is CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus.RAFFIA_FASTPATH_DAILY:
            return raffia_fastpath_daily()
        if self is CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus.RAFFIA_FASTPATH_INSTANT:
            return raffia_fastpath_instant()
        if self is CompositeDocPartialUpdateInfoLastFullIndexingInfoCorpus.DOCJOINS:
            return docjoins()
