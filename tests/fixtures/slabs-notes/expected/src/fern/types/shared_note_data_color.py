

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharedNoteDataColor(enum.StrEnum):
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
        if self is SharedNoteDataColor.DEFAULT:
            return default()
        if self is SharedNoteDataColor.CORAL:
            return coral()
        if self is SharedNoteDataColor.PEACH:
            return peach()
        if self is SharedNoteDataColor.SAND:
            return sand()
        if self is SharedNoteDataColor.MINT:
            return mint()
        if self is SharedNoteDataColor.SAGE:
            return sage()
        if self is SharedNoteDataColor.FOG:
            return fog()
        if self is SharedNoteDataColor.STORM:
            return storm()
        if self is SharedNoteDataColor.DUSK:
            return dusk()
        if self is SharedNoteDataColor.BLOSSOM:
            return blossom()
        if self is SharedNoteDataColor.CLAY:
            return clay()
        if self is SharedNoteDataColor.CHALK:
            return chalk()
