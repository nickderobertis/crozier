

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FieldType(enum.StrEnum):
    RDN = "rdn"
    SAN = "san"
    EXTENSION = "extension"
    KEY_USAGE = "keyUsage"
    EXTENDED_KEY_USAGE = "extendedKeyUsage"

    def visit(
        self,
        rdn: typing.Callable[[], T_Result],
        san: typing.Callable[[], T_Result],
        extension: typing.Callable[[], T_Result],
        key_usage: typing.Callable[[], T_Result],
        extended_key_usage: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FieldType.RDN:
            return rdn()
        if self is FieldType.SAN:
            return san()
        if self is FieldType.EXTENSION:
            return extension()
        if self is FieldType.KEY_USAGE:
            return key_usage()
        if self is FieldType.EXTENDED_KEY_USAGE:
            return extended_key_usage()
