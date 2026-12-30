

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlocklistIdentifierObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    BLOCKLIST_IDENTIFIER = "blocklist_identifier"

    def visit(self, blocklist_identifier: typing.Callable[[], T_Result]) -> T_Result:
        if self is BlocklistIdentifierObject.BLOCKLIST_IDENTIFIER:
            return blocklist_identifier()
