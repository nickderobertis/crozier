

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VerdictSource(enum.StrEnum):
    """
    `imported` rows come from an audit bundle, not from this endpoint.
    """

    USER = "user"
    IMPORTED = "imported"

    def visit(self, user: typing.Callable[[], T_Result], imported: typing.Callable[[], T_Result]) -> T_Result:
        if self is VerdictSource.USER:
            return user()
        if self is VerdictSource.IMPORTED:
            return imported()
