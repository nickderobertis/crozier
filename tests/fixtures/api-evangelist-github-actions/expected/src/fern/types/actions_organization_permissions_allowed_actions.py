

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionsOrganizationPermissionsAllowedActions(enum.StrEnum):
    ALL = "all"
    LOCAL_ONLY = "local_only"
    SELECTED = "selected"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        local_only: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionsOrganizationPermissionsAllowedActions.ALL:
            return all_()
        if self is ActionsOrganizationPermissionsAllowedActions.LOCAL_ONLY:
            return local_only()
        if self is ActionsOrganizationPermissionsAllowedActions.SELECTED:
            return selected()
