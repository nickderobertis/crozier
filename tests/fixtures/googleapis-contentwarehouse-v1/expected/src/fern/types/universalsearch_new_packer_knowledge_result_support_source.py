

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UniversalsearchNewPackerKnowledgeResultSupportSource(enum.StrEnum):
    """
    The source of the result support.
    """

    MAIN_GSR = "MAIN_GSR"
    LIVE_RESULT = "LIVE_RESULT"
    NEWS = "NEWS"
    CLIR_GSR = "CLIR_GSR"
    CONTEXTBOOST_RESULT = "CONTEXTBOOST_RESULT"
    SUPPORT_FROM_KSCORER = "SUPPORT_FROM_KSCORER"
    PERSONALIZED_RESULT = "PERSONALIZED_RESULT"

    def visit(
        self,
        main_gsr: typing.Callable[[], T_Result],
        live_result: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        clir_gsr: typing.Callable[[], T_Result],
        contextboost_result: typing.Callable[[], T_Result],
        support_from_kscorer: typing.Callable[[], T_Result],
        personalized_result: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.MAIN_GSR:
            return main_gsr()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.LIVE_RESULT:
            return live_result()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.NEWS:
            return news()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.CLIR_GSR:
            return clir_gsr()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.CONTEXTBOOST_RESULT:
            return contextboost_result()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.SUPPORT_FROM_KSCORER:
            return support_from_kscorer()
        if self is UniversalsearchNewPackerKnowledgeResultSupportSource.PERSONALIZED_RESULT:
            return personalized_result()
