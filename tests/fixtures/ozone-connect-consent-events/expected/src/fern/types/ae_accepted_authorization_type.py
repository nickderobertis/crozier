

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAcceptedAuthorizationType(enum.StrEnum):
    """
    Specifies to the LFI the type of consent authorization accepted by the TPP when staging the consent
    * Single - The consent should incur a single authorization Step with the LFI
    * Multi - The consent should incur a multi-authorization Step with the LFI
    """

    SINGLE = "Single"
    MULTI = "Multi"

    def visit(self, single: typing.Callable[[], T_Result], multi: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeAcceptedAuthorizationType.SINGLE:
            return single()
        if self is AeAcceptedAuthorizationType.MULTI:
            return multi()
