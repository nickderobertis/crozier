

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrgActionsSecretVisibility(enum.StrEnum):
    ALL = "all"
    PRIVATE = "private"
    SELECTED = "selected"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrgActionsSecretVisibility.ALL:
            return all_()
        if self is OrgActionsSecretVisibility.PRIVATE:
            return private()
        if self is OrgActionsSecretVisibility.SELECTED:
            return selected()
