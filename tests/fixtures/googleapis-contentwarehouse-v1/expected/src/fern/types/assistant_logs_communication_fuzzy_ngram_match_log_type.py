

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsCommunicationFuzzyNgramMatchLogType(enum.StrEnum):
    NONE = "NONE"
    EDIT_DISTANCE = "EDIT_DISTANCE"
    GENIE_PLEXICON_DISTANCE = "GENIE_PLEXICON_DISTANCE"
    GENIE_ALTERNATIVE_RECOGNITION = "GENIE_ALTERNATIVE_RECOGNITION"
    JAPANESE_NAME_TRANSLITERATOR = "JAPANESE_NAME_TRANSLITERATOR"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        edit_distance: typing.Callable[[], T_Result],
        genie_plexicon_distance: typing.Callable[[], T_Result],
        genie_alternative_recognition: typing.Callable[[], T_Result],
        japanese_name_transliterator: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsCommunicationFuzzyNgramMatchLogType.NONE:
            return none()
        if self is AssistantLogsCommunicationFuzzyNgramMatchLogType.EDIT_DISTANCE:
            return edit_distance()
        if self is AssistantLogsCommunicationFuzzyNgramMatchLogType.GENIE_PLEXICON_DISTANCE:
            return genie_plexicon_distance()
        if self is AssistantLogsCommunicationFuzzyNgramMatchLogType.GENIE_ALTERNATIVE_RECOGNITION:
            return genie_alternative_recognition()
        if self is AssistantLogsCommunicationFuzzyNgramMatchLogType.JAPANESE_NAME_TRANSLITERATOR:
            return japanese_name_transliterator()
