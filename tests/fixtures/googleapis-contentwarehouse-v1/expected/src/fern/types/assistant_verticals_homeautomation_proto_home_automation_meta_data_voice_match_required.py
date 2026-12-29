

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired(enum.StrEnum):
    """
    Set to which level of voice match is needed. Enum based on string input from the partner in json sync. Values accepted: "none" (but in this case partners won't set it), "owner" [requires matching one of the creator gaia IDs], or "member" [any recognized voice 'enrolled' on the device]. This may expand; only "owner" is in use for first partner, Tile.
    """

    ANY = "ANY"
    OWNER = "OWNER"
    MEMBER = "MEMBER"

    def visit(
        self,
        any: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
        member: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired.ANY:
            return any()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired.OWNER:
            return owner()
        if self is AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired.MEMBER:
            return member()
