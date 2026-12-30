

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostorePaintedElementLogicalColorProtoColor(enum.StrEnum):
    UNKNOWN_LOGICAL_COLOR = "UNKNOWN_LOGICAL_COLOR"
    WHITE = "WHITE"
    YELLOW = "YELLOW"
    RED = "RED"
    GREEN = "GREEN"
    BLUE = "BLUE"
    BLACK = "BLACK"
    GREY = "GREY"
    ORANGE = "ORANGE"

    def visit(
        self,
        unknown_logical_color: typing.Callable[[], T_Result],
        white: typing.Callable[[], T_Result],
        yellow: typing.Callable[[], T_Result],
        red: typing.Callable[[], T_Result],
        green: typing.Callable[[], T_Result],
        blue: typing.Callable[[], T_Result],
        black: typing.Callable[[], T_Result],
        grey: typing.Callable[[], T_Result],
        orange: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostorePaintedElementLogicalColorProtoColor.UNKNOWN_LOGICAL_COLOR:
            return unknown_logical_color()
        if self is GeostorePaintedElementLogicalColorProtoColor.WHITE:
            return white()
        if self is GeostorePaintedElementLogicalColorProtoColor.YELLOW:
            return yellow()
        if self is GeostorePaintedElementLogicalColorProtoColor.RED:
            return red()
        if self is GeostorePaintedElementLogicalColorProtoColor.GREEN:
            return green()
        if self is GeostorePaintedElementLogicalColorProtoColor.BLUE:
            return blue()
        if self is GeostorePaintedElementLogicalColorProtoColor.BLACK:
            return black()
        if self is GeostorePaintedElementLogicalColorProtoColor.GREY:
            return grey()
        if self is GeostorePaintedElementLogicalColorProtoColor.ORANGE:
            return orange()
