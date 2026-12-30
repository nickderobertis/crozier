

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReservedFolderReaders(enum.StrEnum):
    """
    Who reads inside one of those folders: everyone who reads the space, or the people who read the conversation it is named after.
    """

    SPACE = "space"
    SESSION = "session"

    def visit(self, space: typing.Callable[[], T_Result], session: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReservedFolderReaders.SPACE:
            return space()
        if self is ReservedFolderReaders.SESSION:
            return session()
