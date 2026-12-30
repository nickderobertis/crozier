

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalGroupCreateRequestKind(enum.StrEnum):
    STATIC = "static"
    COMPUTED = "computed"

    def visit(self, static: typing.Callable[[], T_Result], computed: typing.Callable[[], T_Result]) -> T_Result:
        if self is PrincipalGroupCreateRequestKind.STATIC:
            return static()
        if self is PrincipalGroupCreateRequestKind.COMPUTED:
            return computed()
