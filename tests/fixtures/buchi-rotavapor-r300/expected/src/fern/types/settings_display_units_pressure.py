

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettingsDisplayUnitsPressure(enum.StrEnum):
    """
    Choice of unit for indication of (negative) pressure.
    """

    H_PA = "hPa"
    M_BAR = "mBar"
    TORR = "torr"
    MMHG = "mmhg"

    def visit(
        self,
        h_pa: typing.Callable[[], T_Result],
        m_bar: typing.Callable[[], T_Result],
        torr: typing.Callable[[], T_Result],
        mmhg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettingsDisplayUnitsPressure.H_PA:
            return h_pa()
        if self is SettingsDisplayUnitsPressure.M_BAR:
            return m_bar()
        if self is SettingsDisplayUnitsPressure.TORR:
            return torr()
        if self is SettingsDisplayUnitsPressure.MMHG:
            return mmhg()
