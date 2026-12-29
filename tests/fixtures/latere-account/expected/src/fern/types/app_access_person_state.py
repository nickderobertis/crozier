

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppAccessPersonState(enum.StrEnum):
    """
    `pending` until a person signs in at the app with the address, `active` after.
    """

    PENDING = "pending"
    ACTIVE = "active"

    def visit(self, pending: typing.Callable[[], T_Result], active: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppAccessPersonState.PENDING:
            return pending()
        if self is AppAccessPersonState.ACTIVE:
            return active()
