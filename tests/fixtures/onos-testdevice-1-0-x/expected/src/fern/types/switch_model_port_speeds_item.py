

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SwitchModelPortSpeedsItem(enum.StrEnum):
    """
    port speed - these are all the supported speeds on this port, and demonstrates a practical
    use for the leaf-list. Rather than using enum it is using an Identity, and will accept any
    Identity that is based off the 'speed' identity in onf-switch-types
    """

    SPEED100G = "speed-100g"
    SPEED10G = "speed-10g"
    SPEED1G = "speed-1g"
    SPEED25G = "speed-2-5g"
    SPEED400G = "speed-400g"
    SPEED40G = "speed-40g"
    SPEED5G = "speed-5g"
    SPEED_AUTONEG = "speed-autoneg"

    def visit(
        self,
        speed100g: typing.Callable[[], T_Result],
        speed10g: typing.Callable[[], T_Result],
        speed1g: typing.Callable[[], T_Result],
        speed25g: typing.Callable[[], T_Result],
        speed400g: typing.Callable[[], T_Result],
        speed40g: typing.Callable[[], T_Result],
        speed5g: typing.Callable[[], T_Result],
        speed_autoneg: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SwitchModelPortSpeedsItem.SPEED100G:
            return speed100g()
        if self is SwitchModelPortSpeedsItem.SPEED10G:
            return speed10g()
        if self is SwitchModelPortSpeedsItem.SPEED1G:
            return speed1g()
        if self is SwitchModelPortSpeedsItem.SPEED25G:
            return speed25g()
        if self is SwitchModelPortSpeedsItem.SPEED400G:
            return speed400g()
        if self is SwitchModelPortSpeedsItem.SPEED40G:
            return speed40g()
        if self is SwitchModelPortSpeedsItem.SPEED5G:
            return speed5g()
        if self is SwitchModelPortSpeedsItem.SPEED_AUTONEG:
            return speed_autoneg()
