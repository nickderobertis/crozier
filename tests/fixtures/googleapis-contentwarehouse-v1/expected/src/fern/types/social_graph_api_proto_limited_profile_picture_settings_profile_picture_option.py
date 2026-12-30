

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption(enum.StrEnum):
    PROFILE_PICTURE_OPTION_UNSPECIFIED = "PROFILE_PICTURE_OPTION_UNSPECIFIED"
    STANDARD_PROFILE_PICTURE = "STANDARD_PROFILE_PICTURE"
    MONOGRAM = "MONOGRAM"

    def visit(
        self,
        profile_picture_option_unspecified: typing.Callable[[], T_Result],
        standard_profile_picture: typing.Callable[[], T_Result],
        monogram: typing.Callable[[], T_Result],
    ) -> T_Result:
        if (
            self
            is SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption.PROFILE_PICTURE_OPTION_UNSPECIFIED
        ):
            return profile_picture_option_unspecified()
        if self is SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption.STANDARD_PROFILE_PICTURE:
            return standard_profile_picture()
        if self is SocialGraphApiProtoLimitedProfilePictureSettingsProfilePictureOption.MONOGRAM:
            return monogram()
