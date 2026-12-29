

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftEntityProfileKeywordType(enum.StrEnum):
    CONTEXT = "CONTEXT"
    MENTION = "MENTION"
    HEADLINE = "HEADLINE"
    TOPIC = "TOPIC"
    TEMPORAL = "TEMPORAL"
    FREEBASE_TYPE = "FREEBASE_TYPE"
    FREEBASE_NOTABLE_TYPE = "FREEBASE_NOTABLE_TYPE"
    FREEBASE_NOTABLE_FOR = "FREEBASE_NOTABLE_FOR"
    FINE_TYPE = "FINE_TYPE"
    KG_COLLECTION = "KG_COLLECTION"
    HYPERNYM = "HYPERNYM"

    def visit(
        self,
        context: typing.Callable[[], T_Result],
        mention: typing.Callable[[], T_Result],
        headline: typing.Callable[[], T_Result],
        topic: typing.Callable[[], T_Result],
        temporal: typing.Callable[[], T_Result],
        freebase_type: typing.Callable[[], T_Result],
        freebase_notable_type: typing.Callable[[], T_Result],
        freebase_notable_for: typing.Callable[[], T_Result],
        fine_type: typing.Callable[[], T_Result],
        kg_collection: typing.Callable[[], T_Result],
        hypernym: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftEntityProfileKeywordType.CONTEXT:
            return context()
        if self is NlpSaftEntityProfileKeywordType.MENTION:
            return mention()
        if self is NlpSaftEntityProfileKeywordType.HEADLINE:
            return headline()
        if self is NlpSaftEntityProfileKeywordType.TOPIC:
            return topic()
        if self is NlpSaftEntityProfileKeywordType.TEMPORAL:
            return temporal()
        if self is NlpSaftEntityProfileKeywordType.FREEBASE_TYPE:
            return freebase_type()
        if self is NlpSaftEntityProfileKeywordType.FREEBASE_NOTABLE_TYPE:
            return freebase_notable_type()
        if self is NlpSaftEntityProfileKeywordType.FREEBASE_NOTABLE_FOR:
            return freebase_notable_for()
        if self is NlpSaftEntityProfileKeywordType.FINE_TYPE:
            return fine_type()
        if self is NlpSaftEntityProfileKeywordType.KG_COLLECTION:
            return kg_collection()
        if self is NlpSaftEntityProfileKeywordType.HYPERNYM:
            return hypernym()
