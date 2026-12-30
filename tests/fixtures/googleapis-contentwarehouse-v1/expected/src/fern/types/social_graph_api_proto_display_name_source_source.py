

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoDisplayNameSourceSource(enum.StrEnum):
    DISPLAY_NAME_SOURCE_UNSPECIFIED = "DISPLAY_NAME_SOURCE_UNSPECIFIED"
    LIMITED_PROFILE = "LIMITED_PROFILE"
    LIMITED_PROFILE_FULL_NAME = "LIMITED_PROFILE_FULL_NAME"
    LIMITED_PROFILE_SHORTENED_NAME = "LIMITED_PROFILE_SHORTENED_NAME"

    def visit(
        self,
        display_name_source_unspecified: typing.Callable[[], T_Result],
        limited_profile: typing.Callable[[], T_Result],
        limited_profile_full_name: typing.Callable[[], T_Result],
        limited_profile_shortened_name: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoDisplayNameSourceSource.DISPLAY_NAME_SOURCE_UNSPECIFIED:
            return display_name_source_unspecified()
        if self is SocialGraphApiProtoDisplayNameSourceSource.LIMITED_PROFILE:
            return limited_profile()
        if self is SocialGraphApiProtoDisplayNameSourceSource.LIMITED_PROFILE_FULL_NAME:
            return limited_profile_full_name()
        if self is SocialGraphApiProtoDisplayNameSourceSource.LIMITED_PROFILE_SHORTENED_NAME:
            return limited_profile_shortened_name()
