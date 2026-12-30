

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class TextToSpeechVoice(enum.StrEnum):
    """
    A voice to be used. Available values: MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1
    """

    MALE1 = "MALE1"
    FEMALE1 = "FEMALE1"
    FEMALE2 = "FEMALE2"
    SPANISH1 = "SPANISH1"
    FRENCHCANADIAN1 = "FRENCHCANADIAN1"

    def visit(
        self,
        male1: typing.Callable[[], T_Result],
        female1: typing.Callable[[], T_Result],
        female2: typing.Callable[[], T_Result],
        spanish1: typing.Callable[[], T_Result],
        frenchcanadian1: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TextToSpeechVoice.MALE1:
            return male1()
        if self is TextToSpeechVoice.FEMALE1:
            return female1()
        if self is TextToSpeechVoice.FEMALE2:
            return female2()
        if self is TextToSpeechVoice.SPANISH1:
            return spanish1()
        if self is TextToSpeechVoice.FRENCHCANADIAN1:
            return frenchcanadian1()
