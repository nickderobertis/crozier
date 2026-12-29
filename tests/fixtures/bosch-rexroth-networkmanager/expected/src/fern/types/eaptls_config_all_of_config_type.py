

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EaptlsConfigAllOfConfigType(enum.StrEnum):
    EAPTLS = "eaptls"

    def visit(self, eaptls: typing.Callable[[], T_Result]) -> T_Result:
        if self is EaptlsConfigAllOfConfigType.EAPTLS:
            return eaptls()
