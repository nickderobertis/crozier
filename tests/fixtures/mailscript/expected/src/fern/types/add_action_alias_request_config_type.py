

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddActionAliasRequestConfigType(enum.StrEnum):
    ALIAS = "alias"

    def visit(self, alias: typing.Callable[[], T_Result]) -> T_Result:
        if self is AddActionAliasRequestConfigType.ALIAS:
            return alias()
