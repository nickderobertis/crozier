

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActionsOrganizationPermissionsEnabledRepositories(enum.StrEnum):
    ALL = "all"
    NONE = "none"
    SELECTED = "selected"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActionsOrganizationPermissionsEnabledRepositories.ALL:
            return all_()
        if self is ActionsOrganizationPermissionsEnabledRepositories.NONE:
            return none()
        if self is ActionsOrganizationPermissionsEnabledRepositories.SELECTED:
            return selected()
