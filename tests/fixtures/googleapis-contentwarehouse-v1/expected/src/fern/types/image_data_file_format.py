

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageDataFileFormat(enum.StrEnum):
    """
    True file format (not extension).
    """

    FF_INVALID = "FF_INVALID"
    FF_JPG = "FF_JPG"
    FF_GIF = "FF_GIF"
    FF_PNG = "FF_PNG"
    FF_BMP = "FF_BMP"
    FF_SVG = "FF_SVG"
    FF_WEBP = "FF_WEBP"
    FF_ICO = "FF_ICO"
    FF_CRAW = "FF_CRAW"
    FF_HEIF = "FF_HEIF"

    def visit(
        self,
        ff_invalid: typing.Callable[[], T_Result],
        ff_jpg: typing.Callable[[], T_Result],
        ff_gif: typing.Callable[[], T_Result],
        ff_png: typing.Callable[[], T_Result],
        ff_bmp: typing.Callable[[], T_Result],
        ff_svg: typing.Callable[[], T_Result],
        ff_webp: typing.Callable[[], T_Result],
        ff_ico: typing.Callable[[], T_Result],
        ff_craw: typing.Callable[[], T_Result],
        ff_heif: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageDataFileFormat.FF_INVALID:
            return ff_invalid()
        if self is ImageDataFileFormat.FF_JPG:
            return ff_jpg()
        if self is ImageDataFileFormat.FF_GIF:
            return ff_gif()
        if self is ImageDataFileFormat.FF_PNG:
            return ff_png()
        if self is ImageDataFileFormat.FF_BMP:
            return ff_bmp()
        if self is ImageDataFileFormat.FF_SVG:
            return ff_svg()
        if self is ImageDataFileFormat.FF_WEBP:
            return ff_webp()
        if self is ImageDataFileFormat.FF_ICO:
            return ff_ico()
        if self is ImageDataFileFormat.FF_CRAW:
            return ff_craw()
        if self is ImageDataFileFormat.FF_HEIF:
            return ff_heif()
