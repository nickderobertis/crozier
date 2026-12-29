

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionsRepositoryPermissionsAllowedActions(enum.StrEnum):
    ALL = "all"
    LOCAL_ONLY = "local_only"
    SELECTED = "selected"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        local_only: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionsRepositoryPermissionsAllowedActions.ALL:
            return all_()
        if self is ActionsRepositoryPermissionsAllowedActions.LOCAL_ONLY:
            return local_only()
        if self is ActionsRepositoryPermissionsAllowedActions.SELECTED:
            return selected()
