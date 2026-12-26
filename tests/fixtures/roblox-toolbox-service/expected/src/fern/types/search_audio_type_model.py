

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchAudioTypeModel(enum.StrEnum):
    """
    Represents audio type values that will be properly displayed in Swagger UI.
    """

    MUSIC = "Music"
    SOUND_EFFECT = "SoundEffect"

    def visit(self, music: typing.Callable[[], T_Result], sound_effect: typing.Callable[[], T_Result]) -> T_Result:
        if self is SearchAudioTypeModel.MUSIC:
            return music()
        if self is SearchAudioTypeModel.SOUND_EFFECT:
            return sound_effect()
