

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1DocumentContentCategory(enum.StrEnum):
    """
    Indicates the category (image, audio, video etc.) of the original content.
    """

    CONTENT_CATEGORY_UNSPECIFIED = "CONTENT_CATEGORY_UNSPECIFIED"
    CONTENT_CATEGORY_IMAGE = "CONTENT_CATEGORY_IMAGE"
    CONTENT_CATEGORY_AUDIO = "CONTENT_CATEGORY_AUDIO"
    CONTENT_CATEGORY_VIDEO = "CONTENT_CATEGORY_VIDEO"

    def visit(
        self,
        content_category_unspecified: typing.Callable[[], T_Result],
        content_category_image: typing.Callable[[], T_Result],
        content_category_audio: typing.Callable[[], T_Result],
        content_category_video: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1DocumentContentCategory.CONTENT_CATEGORY_UNSPECIFIED:
            return content_category_unspecified()
        if self is GoogleCloudContentwarehouseV1DocumentContentCategory.CONTENT_CATEGORY_IMAGE:
            return content_category_image()
        if self is GoogleCloudContentwarehouseV1DocumentContentCategory.CONTENT_CATEGORY_AUDIO:
            return content_category_audio()
        if self is GoogleCloudContentwarehouseV1DocumentContentCategory.CONTENT_CATEGORY_VIDEO:
            return content_category_video()
