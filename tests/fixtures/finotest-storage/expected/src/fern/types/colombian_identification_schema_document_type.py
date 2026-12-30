

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ColombianIdentificationSchemaDocumentType(enum.StrEnum):
    CC = "CC"
    CE = "CE"

    def visit(self, cc: typing.Callable[[], T_Result], ce: typing.Callable[[], T_Result]) -> T_Result:
        if self is ColombianIdentificationSchemaDocumentType.CC:
            return cc()
        if self is ColombianIdentificationSchemaDocumentType.CE:
            return ce()
