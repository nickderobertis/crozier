

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryGroundingSignalsSentiment(enum.StrEnum):
    UNKNOWN_SENTIMENT = "UNKNOWN_SENTIMENT"
    REJECT = "REJECT"

    def visit(
        self, unknown_sentiment: typing.Callable[[], T_Result], reject: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryGroundingSignalsSentiment.UNKNOWN_SENTIMENT:
            return unknown_sentiment()
        if self is KnowledgeAnswersIntentQueryGroundingSignalsSentiment.REJECT:
            return reject()
