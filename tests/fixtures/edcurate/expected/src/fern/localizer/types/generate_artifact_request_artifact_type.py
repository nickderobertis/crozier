

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GenerateArtifactRequestArtifactType(enum.StrEnum):
    QUIZ = "quiz"
    MINDMAP = "mindmap"
    SUMMARY = "summary"
    FLASHCARDS = "flashcards"
    STUDY_GUIDE = "study_guide"
    BRIEFING_DOC = "briefing_doc"

    def visit(
        self,
        quiz: typing.Callable[[], T_Result],
        mindmap: typing.Callable[[], T_Result],
        summary: typing.Callable[[], T_Result],
        flashcards: typing.Callable[[], T_Result],
        study_guide: typing.Callable[[], T_Result],
        briefing_doc: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GenerateArtifactRequestArtifactType.QUIZ:
            return quiz()
        if self is GenerateArtifactRequestArtifactType.MINDMAP:
            return mindmap()
        if self is GenerateArtifactRequestArtifactType.SUMMARY:
            return summary()
        if self is GenerateArtifactRequestArtifactType.FLASHCARDS:
            return flashcards()
        if self is GenerateArtifactRequestArtifactType.STUDY_GUIDE:
            return study_guide()
        if self is GenerateArtifactRequestArtifactType.BRIEFING_DOC:
            return briefing_doc()
