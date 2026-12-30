

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateLegStreamContent(enum.StrEnum):
    """
    Value advertised as a=content (RFC 4796). Use "alt" for an alternative feed such as a translation.
    """

    MAIN = "main"
    ALT = "alt"
    SPEAKER = "speaker"
    SLIDES = "slides"
    SL = "sl"

    def visit(
        self,
        main: typing.Callable[[], T_Result],
        alt: typing.Callable[[], T_Result],
        speaker: typing.Callable[[], T_Result],
        slides: typing.Callable[[], T_Result],
        sl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateLegStreamContent.MAIN:
            return main()
        if self is CreateLegStreamContent.ALT:
            return alt()
        if self is CreateLegStreamContent.SPEAKER:
            return speaker()
        if self is CreateLegStreamContent.SLIDES:
            return slides()
        if self is CreateLegStreamContent.SL:
            return sl()
