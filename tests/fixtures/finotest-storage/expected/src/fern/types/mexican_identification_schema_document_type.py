

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MexicanIdentificationSchemaDocumentType(enum.StrEnum):
    CC = "CC"
    CE = "CE"

    def visit(self, cc: typing.Callable[[], T_Result], ce: typing.Callable[[], T_Result]) -> T_Result:
        if self is MexicanIdentificationSchemaDocumentType.CC:
            return cc()
        if self is MexicanIdentificationSchemaDocumentType.CE:
            return ce()
