

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IconMimeType(enum.StrEnum):
    """
    Optional MIME type override if the source MIME type is missing or generic. Must be one of: image/png, image/jpeg, image/jpg, image/svg+xml, image/webp.
    """

    IMAGE_PNG = "image/png"
    IMAGE_JPEG = "image/jpeg"
    IMAGE_JPG = "image/jpg"
    IMAGE_SVG_XML = "image/svg+xml"
    IMAGE_WEBP = "image/webp"

    def visit(
        self,
        image_png: typing.Callable[[], T_Result],
        image_jpeg: typing.Callable[[], T_Result],
        image_jpg: typing.Callable[[], T_Result],
        image_svg_xml: typing.Callable[[], T_Result],
        image_webp: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IconMimeType.IMAGE_PNG:
            return image_png()
        if self is IconMimeType.IMAGE_JPEG:
            return image_jpeg()
        if self is IconMimeType.IMAGE_JPG:
            return image_jpg()
        if self is IconMimeType.IMAGE_SVG_XML:
            return image_svg_xml()
        if self is IconMimeType.IMAGE_WEBP:
            return image_webp()
