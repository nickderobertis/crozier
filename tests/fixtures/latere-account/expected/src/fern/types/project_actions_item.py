

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectActionsItem(enum.StrEnum):
    RENAME = "rename"
    EDIT_INSTRUCTIONS = "edit_instructions"
    ADD_APP = "add_app"
    DELETE = "delete"

    def visit(
        self,
        rename: typing.Callable[[], T_Result],
        edit_instructions: typing.Callable[[], T_Result],
        add_app: typing.Callable[[], T_Result],
        delete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProjectActionsItem.RENAME:
            return rename()
        if self is ProjectActionsItem.EDIT_INSTRUCTIONS:
            return edit_instructions()
        if self is ProjectActionsItem.ADD_APP:
            return add_app()
        if self is ProjectActionsItem.DELETE:
            return delete()
