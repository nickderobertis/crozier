

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource(enum.StrEnum):
    """
    Where the annotation has been read from.
    """

    SSTABLE = "SSTABLE"
    LG = "LG"
    TS = "TS"
    PRIVATE_SSTABLE = "PRIVATE_SSTABLE"

    def visit(
        self,
        sstable: typing.Callable[[], T_Result],
        lg: typing.Callable[[], T_Result],
        ts: typing.Callable[[], T_Result],
        private_sstable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource.SSTABLE:
            return sstable()
        if self is KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource.LG:
            return lg()
        if self is KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource.TS:
            return ts()
        if self is KnowledgeAnswersIntentQueryNimbleAnnotationSignalsAnnotationSource.PRIVATE_SSTABLE:
            return private_sstable()
