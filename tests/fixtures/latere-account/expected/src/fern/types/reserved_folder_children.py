

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReservedFolderChildren(enum.StrEnum):
    """
    What a folder directly inside is named after: a conversation's id, a project's id, or, for memory, `you` and `projects`, which holds one folder per project.
    """

    SESSION = "session"
    PROJECT = "project"
    SCOPE = "scope"

    def visit(
        self,
        session: typing.Callable[[], T_Result],
        project: typing.Callable[[], T_Result],
        scope: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReservedFolderChildren.SESSION:
            return session()
        if self is ReservedFolderChildren.PROJECT:
            return project()
        if self is ReservedFolderChildren.SCOPE:
            return scope()
