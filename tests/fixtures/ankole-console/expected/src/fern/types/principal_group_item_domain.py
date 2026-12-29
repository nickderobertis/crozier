

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalGroupItemDomain(enum.StrEnum):
    OPERATOR = "operator"
    DIRECTORY = "directory"
    IM_GROUP = "im_group"

    def visit(
        self,
        operator: typing.Callable[[], T_Result],
        directory: typing.Callable[[], T_Result],
        im_group: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PrincipalGroupItemDomain.OPERATOR:
            return operator()
        if self is PrincipalGroupItemDomain.DIRECTORY:
            return directory()
        if self is PrincipalGroupItemDomain.IM_GROUP:
            return im_group()
