

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsPersonPersonAnnotationSourceItem(enum.StrEnum):
    PERSONAL_CONTACT = "PERSONAL_CONTACT"
    RELATIONSHIP = "RELATIONSHIP"
    NAMES = "NAMES"
    NAME_DETECTION = "NAME_DETECTION"
    SAFT = "SAFT"
    PERSONAL_KNOWLEDGE_GRAPH = "PERSONAL_KNOWLEDGE_GRAPH"
    PRESENCE_PEOPLE_SEARCH = "PRESENCE_PEOPLE_SEARCH"
    LOOSE_TEXT = "LOOSE_TEXT"

    def visit(
        self,
        personal_contact: typing.Callable[[], T_Result],
        relationship: typing.Callable[[], T_Result],
        names: typing.Callable[[], T_Result],
        name_detection: typing.Callable[[], T_Result],
        saft: typing.Callable[[], T_Result],
        personal_knowledge_graph: typing.Callable[[], T_Result],
        presence_people_search: typing.Callable[[], T_Result],
        loose_text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.PERSONAL_CONTACT:
            return personal_contact()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.RELATIONSHIP:
            return relationship()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.NAMES:
            return names()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.NAME_DETECTION:
            return name_detection()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.SAFT:
            return saft()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.PERSONAL_KNOWLEDGE_GRAPH:
            return personal_knowledge_graph()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.PRESENCE_PEOPLE_SEARCH:
            return presence_people_search()
        if self is NlpSemanticParsingModelsPersonPersonAnnotationSourceItem.LOOSE_TEXT:
            return loose_text()
