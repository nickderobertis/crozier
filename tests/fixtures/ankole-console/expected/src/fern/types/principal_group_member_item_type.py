

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalGroupMemberItemType(enum.StrEnum):
    HUMAN = "human"
    AGENT = "agent"
    SYSTEM = "system"

    def visit(
        self,
        human: typing.Callable[[], T_Result],
        agent: typing.Callable[[], T_Result],
        system: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PrincipalGroupMemberItemType.HUMAN:
            return human()
        if self is PrincipalGroupMemberItemType.AGENT:
            return agent()
        if self is PrincipalGroupMemberItemType.SYSTEM:
            return system()
