

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DatasetDescriptionType(enum.StrEnum):
    """
    The type of the dataset
    """

    SPACE = "Space"
    SPACES = "Spaces"
    FILES = "Files"

    def visit(
        self,
        space: typing.Callable[[], T_Result],
        spaces: typing.Callable[[], T_Result],
        files: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DatasetDescriptionType.SPACE:
            return space()
        if self is DatasetDescriptionType.SPACES:
            return spaces()
        if self is DatasetDescriptionType.FILES:
            return files()
