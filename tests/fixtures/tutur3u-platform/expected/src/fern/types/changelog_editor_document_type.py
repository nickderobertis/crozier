

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChangelogEditorDocumentType(enum.StrEnum):
    DOC = "doc"

    def visit(self, doc: typing.Callable[[], T_Result]) -> T_Result:
        if self is ChangelogEditorDocumentType.DOC:
            return doc()
