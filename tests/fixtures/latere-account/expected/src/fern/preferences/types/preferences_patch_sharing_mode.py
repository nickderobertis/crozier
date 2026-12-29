

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PreferencesPatchSharingMode(enum.StrEnum):
    OFF = "off"
    ANYONE = "anyone"

    def visit(self, off: typing.Callable[[], T_Result], anyone: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreferencesPatchSharingMode.OFF:
            return off()
        if self is PreferencesPatchSharingMode.ANYONE:
            return anyone()
