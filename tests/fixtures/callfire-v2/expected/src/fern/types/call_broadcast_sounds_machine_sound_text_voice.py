

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallBroadcastSoundsMachineSoundTextVoice(enum.StrEnum):
    """
    The voice to be used (MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1) for a machine sound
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
        if self is CallBroadcastSoundsMachineSoundTextVoice.MALE1:
            return male1()
        if self is CallBroadcastSoundsMachineSoundTextVoice.FEMALE1:
            return female1()
        if self is CallBroadcastSoundsMachineSoundTextVoice.FEMALE2:
            return female2()
        if self is CallBroadcastSoundsMachineSoundTextVoice.SPANISH1:
            return spanish1()
        if self is CallBroadcastSoundsMachineSoundTextVoice.FRENCHCANADIAN1:
            return frenchcanadian1()
