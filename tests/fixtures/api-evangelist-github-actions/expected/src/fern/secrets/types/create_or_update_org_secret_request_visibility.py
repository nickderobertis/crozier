

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateOrUpdateOrgSecretRequestVisibility(enum.StrEnum):
    ALL = "all"
    PRIVATE = "private"
    SELECTED = "selected"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        private: typing.Callable[[], T_Result],
        selected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateOrUpdateOrgSecretRequestVisibility.ALL:
            return all_()
        if self is CreateOrUpdateOrgSecretRequestVisibility.PRIVATE:
            return private()
        if self is CreateOrUpdateOrgSecretRequestVisibility.SELECTED:
            return selected()
