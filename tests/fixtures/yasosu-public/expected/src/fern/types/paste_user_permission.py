

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PasteUserPermission(enum.StrEnum):
    EDIT = "edit"
    DELETE = "delete"

    def visit(self, edit: typing.Callable[[], T_Result], delete: typing.Callable[[], T_Result]) -> T_Result:
        if self is PasteUserPermission.EDIT:
            return edit()
        if self is PasteUserPermission.DELETE:
            return delete()
