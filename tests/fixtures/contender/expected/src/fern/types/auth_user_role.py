

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthUserRole(enum.StrEnum):
    """
    Vestigial — always 'owner'; removed next release
    """

    OWNER = "owner"

    def visit(self, owner: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthUserRole.OWNER:
            return owner()
