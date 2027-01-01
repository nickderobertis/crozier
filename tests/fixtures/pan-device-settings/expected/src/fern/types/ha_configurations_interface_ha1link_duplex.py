

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HaConfigurationsInterfaceHa1LinkDuplex(enum.StrEnum):
    """
    HA1 link duplex
    """

    AUTO = "auto"
    HALF = "half"
    FULL = "full"

    def visit(
        self,
        auto: typing.Callable[[], T_Result],
        half: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HaConfigurationsInterfaceHa1LinkDuplex.AUTO:
            return auto()
        if self is HaConfigurationsInterfaceHa1LinkDuplex.HALF:
            return half()
        if self is HaConfigurationsInterfaceHa1LinkDuplex.FULL:
            return full()
