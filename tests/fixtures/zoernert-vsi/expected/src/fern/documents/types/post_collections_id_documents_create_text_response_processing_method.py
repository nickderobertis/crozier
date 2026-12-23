

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostCollectionsIdDocumentsCreateTextResponseProcessingMethod(enum.StrEnum):
    RECURSIVE = "recursive"
    STANDARD = "standard"

    def visit(self, recursive: typing.Callable[[], T_Result], standard: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostCollectionsIdDocumentsCreateTextResponseProcessingMethod.RECURSIVE:
            return recursive()
        if self is PostCollectionsIdDocumentsCreateTextResponseProcessingMethod.STANDARD:
            return standard()
