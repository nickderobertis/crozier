

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPronunciationLearningSource(enum.StrEnum):
    LEARNING_SOURCE_UNKNOWN = "LEARNING_SOURCE_UNKNOWN"
    EXPLICIT_YOUR_PEOPLE_UI = "EXPLICIT_YOUR_PEOPLE_UI"
    INFERRED_COMMS_DIALOG = "INFERRED_COMMS_DIALOG"

    def visit(
        self,
        learning_source_unknown: typing.Callable[[], T_Result],
        explicit_your_people_ui: typing.Callable[[], T_Result],
        inferred_comms_dialog: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoPronunciationLearningSource.LEARNING_SOURCE_UNKNOWN:
            return learning_source_unknown()
        if self is SocialGraphApiProtoPronunciationLearningSource.EXPLICIT_YOUR_PEOPLE_UI:
            return explicit_your_people_ui()
        if self is SocialGraphApiProtoPronunciationLearningSource.INFERRED_COMMS_DIALOG:
            return inferred_comms_dialog()
