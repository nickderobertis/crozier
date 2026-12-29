

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EapttlsConfigAllOfConfigType(enum.StrEnum):
    EAPTTLS = "eapttls"

    def visit(self, eapttls: typing.Callable[[], T_Result]) -> T_Result:
        if self is EapttlsConfigAllOfConfigType.EAPTTLS:
            return eapttls()
