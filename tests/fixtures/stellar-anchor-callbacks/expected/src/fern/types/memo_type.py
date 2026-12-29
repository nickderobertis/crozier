

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MemoType(enum.StrEnum):
    """
    The memo type of the transaction in the Stellar network. Should be present if memo is not null.
    """

    TEXT_ID_HASH = "text id hash"

    def visit(self, text_id_hash: typing.Callable[[], T_Result]) -> T_Result:
        if self is MemoType.TEXT_ID_HASH:
            return text_id_hash()
