

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageSafesearchContentOffensiveSymbolMatchType(enum.StrEnum):
    INVALID = "INVALID"
    SWASTIKA_WHITE_ON_BLACK = "SWASTIKA_WHITE_ON_BLACK"
    SWASTIKA_BLACK_ON_WHITE = "SWASTIKA_BLACK_ON_WHITE"
    SWASTIKA_BLACK_ON_WHITE_ROTATED = "SWASTIKA_BLACK_ON_WHITE_ROTATED"
    NAZI_YELLOW_BADGE = "NAZI_YELLOW_BADGE"

    def visit(
        self,
        invalid: typing.Callable[[], T_Result],
        swastika_white_on_black: typing.Callable[[], T_Result],
        swastika_black_on_white: typing.Callable[[], T_Result],
        swastika_black_on_white_rotated: typing.Callable[[], T_Result],
        nazi_yellow_badge: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageSafesearchContentOffensiveSymbolMatchType.INVALID:
            return invalid()
        if self is ImageSafesearchContentOffensiveSymbolMatchType.SWASTIKA_WHITE_ON_BLACK:
            return swastika_white_on_black()
        if self is ImageSafesearchContentOffensiveSymbolMatchType.SWASTIKA_BLACK_ON_WHITE:
            return swastika_black_on_white()
        if self is ImageSafesearchContentOffensiveSymbolMatchType.SWASTIKA_BLACK_ON_WHITE_ROTATED:
            return swastika_black_on_white_rotated()
        if self is ImageSafesearchContentOffensiveSymbolMatchType.NAZI_YELLOW_BADGE:
            return nazi_yellow_badge()
