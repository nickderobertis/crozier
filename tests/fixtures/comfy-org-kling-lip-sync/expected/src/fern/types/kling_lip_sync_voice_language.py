

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KlingLipSyncVoiceLanguage(enum.StrEnum):
    """
    The voice language corresponds to the Voice ID.
    """

    ZH = "zh"
    EN = "en"

    def visit(self, zh: typing.Callable[[], T_Result], en: typing.Callable[[], T_Result]) -> T_Result:
        if self is KlingLipSyncVoiceLanguage.ZH:
            return zh()
        if self is KlingLipSyncVoiceLanguage.EN:
            return en()
