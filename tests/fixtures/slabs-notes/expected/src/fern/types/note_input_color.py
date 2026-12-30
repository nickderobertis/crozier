

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NoteInputColor(enum.StrEnum):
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
        if self is NoteInputColor.DEFAULT:
            return default()
        if self is NoteInputColor.CORAL:
            return coral()
        if self is NoteInputColor.PEACH:
            return peach()
        if self is NoteInputColor.SAND:
            return sand()
        if self is NoteInputColor.MINT:
            return mint()
        if self is NoteInputColor.SAGE:
            return sage()
        if self is NoteInputColor.FOG:
            return fog()
        if self is NoteInputColor.STORM:
            return storm()
        if self is NoteInputColor.DUSK:
            return dusk()
        if self is NoteInputColor.BLOSSOM:
            return blossom()
        if self is NoteInputColor.CLAY:
            return clay()
        if self is NoteInputColor.CHALK:
            return chalk()
