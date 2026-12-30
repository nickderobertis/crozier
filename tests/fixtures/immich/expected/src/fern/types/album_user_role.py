

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlbumUserRole(enum.StrEnum):
    """
    Album user role
    """

    EDITOR = "editor"
    OWNER = "owner"
    VIEWER = "viewer"

    def visit(
        self,
        editor: typing.Callable[[], T_Result],
        owner: typing.Callable[[], T_Result],
        viewer: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlbumUserRole.EDITOR:
            return editor()
        if self is AlbumUserRole.OWNER:
            return owner()
        if self is AlbumUserRole.VIEWER:
            return viewer()
