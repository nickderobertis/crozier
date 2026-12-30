

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Kind(enum.StrEnum):
    """
    Which kind of stanza
    """

    MESSAGE = "message"
    PRESENCE = "presence"
    IQ = "iq"

    def visit(
        self,
        message: typing.Callable[[], T_Result],
        presence: typing.Callable[[], T_Result],
        iq: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Kind.MESSAGE:
            return message()
        if self is Kind.PRESENCE:
            return presence()
        if self is Kind.IQ:
            return iq()
