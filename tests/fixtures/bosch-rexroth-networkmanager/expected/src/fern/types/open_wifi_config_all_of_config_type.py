

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OpenWifiConfigAllOfConfigType(enum.StrEnum):
    OPEN = "open"

    def visit(self, open: typing.Callable[[], T_Result]) -> T_Result:
        if self is OpenWifiConfigAllOfConfigType.OPEN:
            return open()
