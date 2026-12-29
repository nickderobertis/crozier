

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SingVoiceRequestVoice(enum.StrEnum):
    MALE = "male"
    FEMALE = "female"
    NEUTRAL = "neutral"

    def visit(
        self,
        male: typing.Callable[[], T_Result],
        female: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SingVoiceRequestVoice.MALE:
            return male()
        if self is SingVoiceRequestVoice.FEMALE:
            return female()
        if self is SingVoiceRequestVoice.NEUTRAL:
            return neutral()
