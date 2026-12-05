

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfficeAddressType(enum.StrEnum):
    POSTAL_ADDRESS = "PostalAddress"

    def visit(self, postal_address: typing.Callable[[], T_Result]) -> T_Result:
        if self is OfficeAddressType.POSTAL_ADDRESS:
            return postal_address()
