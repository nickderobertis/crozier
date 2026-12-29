

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem(enum.StrEnum):
    UNKNOWN_ITEM_TYPE = "UNKNOWN_ITEM_TYPE"
    DEVICE = "DEVICE"
    ROOM = "ROOM"
    PLACE = "PLACE"
    GROUP = "GROUP"
    SCENE = "SCENE"
    STRUCTURE = "STRUCTURE"

    def visit(
        self,
        unknown_item_type: typing.Callable[[], T_Result],
        device: typing.Callable[[], T_Result],
        room: typing.Callable[[], T_Result],
        place: typing.Callable[[], T_Result],
        group: typing.Callable[[], T_Result],
        scene: typing.Callable[[], T_Result],
        structure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.UNKNOWN_ITEM_TYPE:
            return unknown_item_type()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.DEVICE:
            return device()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.ROOM:
            return room()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.PLACE:
            return place()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.GROUP:
            return group()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.SCENE:
            return scene()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem.STRUCTURE:
            return structure()
