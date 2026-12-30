

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType(enum.StrEnum):
    UNKNOWN_SOURCE_TYPE = "UNKNOWN_SOURCE_TYPE"
    PLACE = "PLACE"
    SCOOBY_MANUAL = "SCOOBY_MANUAL"
    SCOOBY_GOOGLE_VOICE = "SCOOBY_GOOGLE_VOICE"
    SCOOBY_CSA = "SCOOBY_CSA"
    SCOOBY_KNOWLEDGE_GRAPH = "SCOOBY_KNOWLEDGE_GRAPH"

    def visit(
        self,
        unknown_source_type: typing.Callable[[], T_Result],
        place: typing.Callable[[], T_Result],
        scooby_manual: typing.Callable[[], T_Result],
        scooby_google_voice: typing.Callable[[], T_Result],
        scooby_csa: typing.Callable[[], T_Result],
        scooby_knowledge_graph: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.UNKNOWN_SOURCE_TYPE:
            return unknown_source_type()
        if self is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.PLACE:
            return place()
        if self is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.SCOOBY_MANUAL:
            return scooby_manual()
        if self is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.SCOOBY_GOOGLE_VOICE:
            return scooby_google_voice()
        if self is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.SCOOBY_CSA:
            return scooby_csa()
        if (
            self
            is AppsPeopleOzExternalMergedpeopleapiCallerIdExtendedDataCallerIdSourceSourceType.SCOOBY_KNOWLEDGE_GRAPH
        ):
            return scooby_knowledge_graph()
