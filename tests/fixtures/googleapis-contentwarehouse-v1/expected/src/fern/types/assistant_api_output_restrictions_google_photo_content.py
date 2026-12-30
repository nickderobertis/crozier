

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiOutputRestrictionsGooglePhotoContent(enum.StrEnum):
    """
    The type of Google Photo content which the device can output.
    """

    ALL_PHOTO_CONTENT = "ALL_PHOTO_CONTENT"
    NO_RESTRICTED_PHOTO_CONTENT = "NO_RESTRICTED_PHOTO_CONTENT"

    def visit(
        self,
        all_photo_content: typing.Callable[[], T_Result],
        no_restricted_photo_content: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiOutputRestrictionsGooglePhotoContent.ALL_PHOTO_CONTENT:
            return all_photo_content()
        if self is AssistantApiOutputRestrictionsGooglePhotoContent.NO_RESTRICTED_PHOTO_CONTENT:
            return no_restricted_photo_content()
