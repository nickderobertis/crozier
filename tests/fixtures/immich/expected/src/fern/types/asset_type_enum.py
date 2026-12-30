

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetTypeEnum(enum.StrEnum):
    """
    Asset type
    """

    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    AUDIO = "AUDIO"
    OTHER = "OTHER"

    def visit(
        self,
        image: typing.Callable[[], T_Result],
        video: typing.Callable[[], T_Result],
        audio: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetTypeEnum.IMAGE:
            return image()
        if self is AssetTypeEnum.VIDEO:
            return video()
        if self is AssetTypeEnum.AUDIO:
            return audio()
        if self is AssetTypeEnum.OTHER:
            return other()
