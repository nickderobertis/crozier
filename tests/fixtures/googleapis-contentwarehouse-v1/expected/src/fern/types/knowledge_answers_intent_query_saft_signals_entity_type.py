

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQuerySaftSignalsEntityType(enum.StrEnum):
    UNMARKED = "UNMARKED"
    PERSON = "PERSON"
    NOMINAL_PERSON = "NOMINAL_PERSON"
    ORGANIZATION = "ORGANIZATION"
    LOCATION = "LOCATION"
    OTHER = "OTHER"

    def visit(
        self,
        unmarked: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        nominal_person: typing.Callable[[], T_Result],
        organization: typing.Callable[[], T_Result],
        location: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.UNMARKED:
            return unmarked()
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.PERSON:
            return person()
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.NOMINAL_PERSON:
            return nominal_person()
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.ORGANIZATION:
            return organization()
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.LOCATION:
            return location()
        if self is KnowledgeAnswersIntentQuerySaftSignalsEntityType.OTHER:
            return other()
