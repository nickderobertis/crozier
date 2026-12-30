

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSaftTokenBreakLevel(enum.StrEnum):
    NO_BREAK = "NO_BREAK"
    SPACE_BREAK = "SPACE_BREAK"
    LINE_BREAK = "LINE_BREAK"
    SENTENCE_BREAK = "SENTENCE_BREAK"
    PARAGRAPH_BREAK = "PARAGRAPH_BREAK"
    SECTION_BREAK = "SECTION_BREAK"
    CHAPTER_BREAK = "CHAPTER_BREAK"

    def visit(
        self,
        no_break: typing.Callable[[], T_Result],
        space_break: typing.Callable[[], T_Result],
        line_break: typing.Callable[[], T_Result],
        sentence_break: typing.Callable[[], T_Result],
        paragraph_break: typing.Callable[[], T_Result],
        section_break: typing.Callable[[], T_Result],
        chapter_break: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSaftTokenBreakLevel.NO_BREAK:
            return no_break()
        if self is NlpSaftTokenBreakLevel.SPACE_BREAK:
            return space_break()
        if self is NlpSaftTokenBreakLevel.LINE_BREAK:
            return line_break()
        if self is NlpSaftTokenBreakLevel.SENTENCE_BREAK:
            return sentence_break()
        if self is NlpSaftTokenBreakLevel.PARAGRAPH_BREAK:
            return paragraph_break()
        if self is NlpSaftTokenBreakLevel.SECTION_BREAK:
            return section_break()
        if self is NlpSaftTokenBreakLevel.CHAPTER_BREAK:
            return chapter_break()
