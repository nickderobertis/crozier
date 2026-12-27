

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ExtensionValueEncoding(enum.StrEnum):
    UTF8STRING = "UTF8String"
    IA5STRING = "IA5String"
    PRINTABLE_STRING = "PrintableString"
    OCTET_STRING = "OctetString"
    BIT_STRING = "BitString"
    DER = "DER"

    def visit(
        self,
        utf8string: typing.Callable[[], T_Result],
        ia5string: typing.Callable[[], T_Result],
        printable_string: typing.Callable[[], T_Result],
        octet_string: typing.Callable[[], T_Result],
        bit_string: typing.Callable[[], T_Result],
        der: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ExtensionValueEncoding.UTF8STRING:
            return utf8string()
        if self is ExtensionValueEncoding.IA5STRING:
            return ia5string()
        if self is ExtensionValueEncoding.PRINTABLE_STRING:
            return printable_string()
        if self is ExtensionValueEncoding.OCTET_STRING:
            return octet_string()
        if self is ExtensionValueEncoding.BIT_STRING:
            return bit_string()
        if self is ExtensionValueEncoding.DER:
            return der()
