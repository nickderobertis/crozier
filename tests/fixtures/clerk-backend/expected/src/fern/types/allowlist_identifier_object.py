

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AllowlistIdentifierObject(enum.StrEnum):
    """
    String representing the object's type. Objects of the same type share the same value.
    """

    ALLOWLIST_IDENTIFIER = "allowlist_identifier"

    def visit(self, allowlist_identifier: typing.Callable[[], T_Result]) -> T_Result:
        if self is AllowlistIdentifierObject.ALLOWLIST_IDENTIFIER:
            return allowlist_identifier()
