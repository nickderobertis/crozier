

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateMissionLayerByGuidRequestType(enum.StrEnum):
    GROUP = "GROUP"
    UID = "UID"
    CONTENTS = "CONTENTS"
    MAPLAYER = "MAPLAYER"
    ITEM = "ITEM"

    def visit(
        self,
        group: typing.Callable[[], T_Result],
        uid: typing.Callable[[], T_Result],
        contents: typing.Callable[[], T_Result],
        maplayer: typing.Callable[[], T_Result],
        item: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateMissionLayerByGuidRequestType.GROUP:
            return group()
        if self is CreateMissionLayerByGuidRequestType.UID:
            return uid()
        if self is CreateMissionLayerByGuidRequestType.CONTENTS:
            return contents()
        if self is CreateMissionLayerByGuidRequestType.MAPLAYER:
            return maplayer()
        if self is CreateMissionLayerByGuidRequestType.ITEM:
            return item()
