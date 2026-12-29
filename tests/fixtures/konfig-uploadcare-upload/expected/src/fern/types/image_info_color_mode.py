

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageInfoColorMode(enum.StrEnum):
    """
    Image color mode.
    """

    RGB = "RGB"
    RGBA = "RGBA"
    RGBX = "RGBX"
    L = "L"
    LA = "LA"
    P = "P"
    PA = "PA"
    CMYK = "CMYK"
    Y_CB_CR = "YCbCr"
    HSV = "HSV"
    LAB = "LAB"

    def visit(
        self,
        rgb: typing.Callable[[], T_Result],
        rgba: typing.Callable[[], T_Result],
        rgbx: typing.Callable[[], T_Result],
        l: typing.Callable[[], T_Result],
        la: typing.Callable[[], T_Result],
        p: typing.Callable[[], T_Result],
        pa: typing.Callable[[], T_Result],
        cmyk: typing.Callable[[], T_Result],
        y_cb_cr: typing.Callable[[], T_Result],
        hsv: typing.Callable[[], T_Result],
        lab: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageInfoColorMode.RGB:
            return rgb()
        if self is ImageInfoColorMode.RGBA:
            return rgba()
        if self is ImageInfoColorMode.RGBX:
            return rgbx()
        if self is ImageInfoColorMode.L:
            return l()
        if self is ImageInfoColorMode.LA:
            return la()
        if self is ImageInfoColorMode.P:
            return p()
        if self is ImageInfoColorMode.PA:
            return pa()
        if self is ImageInfoColorMode.CMYK:
            return cmyk()
        if self is ImageInfoColorMode.Y_CB_CR:
            return y_cb_cr()
        if self is ImageInfoColorMode.HSV:
            return hsv()
        if self is ImageInfoColorMode.LAB:
            return lab()
