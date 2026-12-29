

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SchemasImageInfoColorMode(enum.StrEnum):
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
        if self is SchemasImageInfoColorMode.RGB:
            return rgb()
        if self is SchemasImageInfoColorMode.RGBA:
            return rgba()
        if self is SchemasImageInfoColorMode.RGBX:
            return rgbx()
        if self is SchemasImageInfoColorMode.L:
            return l()
        if self is SchemasImageInfoColorMode.LA:
            return la()
        if self is SchemasImageInfoColorMode.P:
            return p()
        if self is SchemasImageInfoColorMode.PA:
            return pa()
        if self is SchemasImageInfoColorMode.CMYK:
            return cmyk()
        if self is SchemasImageInfoColorMode.Y_CB_CR:
            return y_cb_cr()
        if self is SchemasImageInfoColorMode.HSV:
            return hsv()
        if self is SchemasImageInfoColorMode.LAB:
            return lab()
