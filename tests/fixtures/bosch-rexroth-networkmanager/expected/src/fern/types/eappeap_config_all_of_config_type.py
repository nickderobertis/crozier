

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EappeapConfigAllOfConfigType(enum.StrEnum):
    EAPPEAP = "eappeap"

    def visit(self, eappeap: typing.Callable[[], T_Result]) -> T_Result:
        if self is EappeapConfigAllOfConfigType.EAPPEAP:
            return eappeap()
