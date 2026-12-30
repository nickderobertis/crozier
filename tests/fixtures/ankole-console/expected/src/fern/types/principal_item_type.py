

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalItemType(enum.StrEnum):
    HUMAN = "human"
    AGENT = "agent"
    SYSTEM = "system"

    def visit(
        self,
        human: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PrincipalItemType.HUMAN:
            return human()
        if self is PrincipalItemType.AGENT:
            return agent()
        if self is PrincipalItemType.SYSTEM:
            return system()
