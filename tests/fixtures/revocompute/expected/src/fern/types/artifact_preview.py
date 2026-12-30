

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ArtifactPreview(enum.StrEnum):
    STRUCTURE = "structure"
    IMAGE = "image"
    TABLE = "table"
    TEXT = "text"

    def visit(
        self,
        structure: typing.Callable[[], T_Result],
        image: typing.Callable[[], T_Result],
        table: typing.Callable[[], T_Result],
        text: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ArtifactPreview.STRUCTURE:
            return structure()
        if self is ArtifactPreview.IMAGE:
            return image()
        if self is ArtifactPreview.TABLE:
            return table()
        if self is ArtifactPreview.TEXT:
            return text()
