

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SessionSettingsSessionSettingsNatDippOversub(enum.StrEnum):
    """
    NAT oversubscription rate
    """

    ONE_X = "1x"
    TWO_X = "2x"
    FOUR_X = "4x"
    EIGHT_X = "8x"

    def visit(
        self,
        one_x: typing.Callable[[], T_Result],
        two_x: typing.Callable[[], T_Result],
        four_x: typing.Callable[[], T_Result],
        eight_x: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SessionSettingsSessionSettingsNatDippOversub.ONE_X:
            return one_x()
        if self is SessionSettingsSessionSettingsNatDippOversub.TWO_X:
            return two_x()
        if self is SessionSettingsSessionSettingsNatDippOversub.FOUR_X:
            return four_x()
        if self is SessionSettingsSessionSettingsNatDippOversub.EIGHT_X:
            return eight_x()
