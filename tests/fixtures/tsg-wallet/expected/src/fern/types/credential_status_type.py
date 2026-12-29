

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CredentialStatusType(enum.StrEnum):
    BITSTRING_STATUS_LIST_ENTRY = "BitstringStatusListEntry"

    def visit(self, bitstring_status_list_entry: typing.Callable[[], T_Result]) -> T_Result:
        if self is CredentialStatusType.BITSTRING_STATUS_LIST_ENTRY:
            return bitstring_status_list_entry()
