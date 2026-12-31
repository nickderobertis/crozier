

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MotdColor(enum.StrEnum):
    """
    The following list details the supported values and their colors.

    - `color1` = Red
    - `color2` = Green
    - `color3` = Blue
    - `color4` = Yellow
    - `color5` = Copper
    - `color6` = Orange
    - `color7` = Purple
    - `color8` = Gray
    - `color9` = Light Green
    - `color10` = Cyan
    - `color11` = Light Gray
    - `color12` = Blue Gray
    - `color13` = Lime
    - `color14` = Black
    - `color15` = Gold
    - `color16` = Brown
    - `color17` = Olive
    """

    COLOR1 = "color1"
    COLOR2 = "color2"
    COLOR3 = "color3"
    COLOR4 = "color4"
    COLOR5 = "color5"
    COLOR6 = "color6"
    COLOR7 = "color7"
    COLOR8 = "color8"
    COLOR9 = "color9"
    COLOR10 = "color10"
    COLOR11 = "color11"
    COLOR12 = "color12"
    COLOR13 = "color13"
    COLOR14 = "color14"
    COLOR15 = "color15"
    COLOR16 = "color16"
    COLOR17 = "color17"

    def visit(
        self,
        color1: typing.Callable[[], T_Result],
        color2: typing.Callable[[], T_Result],
        color3: typing.Callable[[], T_Result],
        color4: typing.Callable[[], T_Result],
        color5: typing.Callable[[], T_Result],
        color6: typing.Callable[[], T_Result],
        color7: typing.Callable[[], T_Result],
        color8: typing.Callable[[], T_Result],
        color9: typing.Callable[[], T_Result],
        color10: typing.Callable[[], T_Result],
        color11: typing.Callable[[], T_Result],
        color12: typing.Callable[[], T_Result],
        color13: typing.Callable[[], T_Result],
        color14: typing.Callable[[], T_Result],
        color15: typing.Callable[[], T_Result],
        color16: typing.Callable[[], T_Result],
        color17: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MotdColor.COLOR1:
            return color1()
        if self is MotdColor.COLOR2:
            return color2()
        if self is MotdColor.COLOR3:
            return color3()
        if self is MotdColor.COLOR4:
            return color4()
        if self is MotdColor.COLOR5:
            return color5()
        if self is MotdColor.COLOR6:
            return color6()
        if self is MotdColor.COLOR7:
            return color7()
        if self is MotdColor.COLOR8:
            return color8()
        if self is MotdColor.COLOR9:
            return color9()
        if self is MotdColor.COLOR10:
            return color10()
        if self is MotdColor.COLOR11:
            return color11()
        if self is MotdColor.COLOR12:
            return color12()
        if self is MotdColor.COLOR13:
            return color13()
        if self is MotdColor.COLOR14:
            return color14()
        if self is MotdColor.COLOR15:
            return color15()
        if self is MotdColor.COLOR16:
            return color16()
        if self is MotdColor.COLOR17:
            return color17()
