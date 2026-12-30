

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCastCapabilitiesGroupType(enum.StrEnum):
    NONE = "NONE"
    STATIC_GROUP = "STATIC_GROUP"
    DYNAMIC_GROUP = "DYNAMIC_GROUP"
    STEREO_PAIR = "STEREO_PAIR"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        static_group: typing.Callable[[], T_Result],
        dynamic_group: typing.Callable[[], T_Result],
        stereo_pair: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCastCapabilitiesGroupType.NONE:
            return none()
        if self is AssistantApiCastCapabilitiesGroupType.STATIC_GROUP:
            return static_group()
        if self is AssistantApiCastCapabilitiesGroupType.DYNAMIC_GROUP:
            return dynamic_group()
        if self is AssistantApiCastCapabilitiesGroupType.STEREO_PAIR:
            return stereo_pair()
