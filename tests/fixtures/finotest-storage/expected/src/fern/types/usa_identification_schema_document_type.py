

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsaIdentificationSchemaDocumentType(enum.StrEnum):
    PP = "PP"
    CE = "CE"

    def visit(self, pp: typing.Callable[[], T_Result], ce: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsaIdentificationSchemaDocumentType.PP:
            return pp()
        if self is UsaIdentificationSchemaDocumentType.CE:
            return ce()
