

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantRemindersAttachmentSurfaceTypeItem(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    ANDROID_PHONE = "ANDROID_PHONE"

    def visit(
        self, unspecified: typing.Callable[[], T_Result], android_phone: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantRemindersAttachmentSurfaceTypeItem.UNSPECIFIED:
            return unspecified()
        if self is AssistantRemindersAttachmentSurfaceTypeItem.ANDROID_PHONE:
            return android_phone()
