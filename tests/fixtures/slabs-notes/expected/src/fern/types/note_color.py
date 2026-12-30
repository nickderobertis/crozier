

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NoteColor(enum.StrEnum):
    DEFAULT = "default"
    CORAL = "coral"
    PEACH = "peach"
    SAND = "sand"
    MINT = "mint"
    SAGE = "sage"
    FOG = "fog"
    STORM = "storm"
    DUSK = "dusk"
    BLOSSOM = "blossom"
    CLAY = "clay"
    CHALK = "chalk"

    def visit(
        self,
        default: typing.Callable[[], T_Result],
        coral: typing.Callable[[], T_Result],
        peach: typing.Callable[[], T_Result],
        sand: typing.Callable[[], T_Result],
        mint: typing.Callable[[], T_Result],
        sage: typing.Callable[[], T_Result],
        fog: typing.Callable[[], T_Result],
        storm: typing.Callable[[], T_Result],
        dusk: typing.Callable[[], T_Result],
        blossom: typing.Callable[[], T_Result],
        clay: typing.Callable[[], T_Result],
        chalk: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NoteColor.DEFAULT:
            return default()
        if self is NoteColor.CORAL:
            return coral()
        if self is NoteColor.PEACH:
            return peach()
        if self is NoteColor.SAND:
            return sand()
        if self is NoteColor.MINT:
            return mint()
        if self is NoteColor.SAGE:
            return sage()
        if self is NoteColor.FOG:
            return fog()
        if self is NoteColor.STORM:
            return storm()
        if self is NoteColor.DUSK:
            return dusk()
        if self is NoteColor.BLOSSOM:
            return blossom()
        if self is NoteColor.CLAY:
            return clay()
        if self is NoteColor.CHALK:
            return chalk()
