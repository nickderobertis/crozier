

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProviderAuthMethodPromptsItemTextWhenOp(enum.StrEnum):
    EQ = "eq"
    NEQ = "neq"

    def visit(self, eq: typing.Callable[[], T_Result], neq: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProviderAuthMethodPromptsItemTextWhenOp.EQ:
            return eq()
        if self is ProviderAuthMethodPromptsItemTextWhenOp.NEQ:
            return neq()
