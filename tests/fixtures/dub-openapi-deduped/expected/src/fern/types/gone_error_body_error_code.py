

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoneErrorBodyErrorCode(enum.StrEnum):
    """
    A short code indicating the error code returned.
    """

    INVITE_EXPIRED = "invite_expired"

    def visit(self, invite_expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is GoneErrorBodyErrorCode.INVITE_EXPIRED:
            return invite_expired()
