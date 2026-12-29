

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderAuthMethodPromptsItemSelectWhenOp(enum.StrEnum):
    EQ = "eq"
    NEQ = "neq"

    def visit(self, eq: typing.Callable[[], T_Result], neq: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderAuthMethodPromptsItemSelectWhenOp.EQ:
            return eq()
        if self is ProviderAuthMethodPromptsItemSelectWhenOp.NEQ:
            return neq()
