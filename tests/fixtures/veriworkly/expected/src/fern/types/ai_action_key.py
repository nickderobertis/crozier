

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AiActionKey(enum.StrEnum):
    REWRITE_SHORT_TEXT = "rewrite_short_text"
    REWRITE_SECTION = "rewrite_section"
    GENERATE_SECTION = "generate_section"
    GENERATE_PORTFOLIO_COPY = "generate_portfolio_copy"
    GENERATE_COVER_LETTER = "generate_cover_letter"
    TAILOR_RESUME_TO_JOB = "tailor_resume_to_job"
    GENERATE_DOCUMENT = "generate_document"

    def visit(
        self,
        rewrite_short_text: typing.Callable[[], T_Result],
        rewrite_section: typing.Callable[[], T_Result],
        generate_section: typing.Callable[[], T_Result],
        generate_portfolio_copy: typing.Callable[[], T_Result],
        generate_cover_letter: typing.Callable[[], T_Result],
        tailor_resume_to_job: typing.Callable[[], T_Result],
        generate_document: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AiActionKey.REWRITE_SHORT_TEXT:
            return rewrite_short_text()
        if self is AiActionKey.REWRITE_SECTION:
            return rewrite_section()
        if self is AiActionKey.GENERATE_SECTION:
            return generate_section()
        if self is AiActionKey.GENERATE_PORTFOLIO_COPY:
            return generate_portfolio_copy()
        if self is AiActionKey.GENERATE_COVER_LETTER:
            return generate_cover_letter()
        if self is AiActionKey.TAILOR_RESUME_TO_JOB:
            return tailor_resume_to_job()
        if self is AiActionKey.GENERATE_DOCUMENT:
            return generate_document()
