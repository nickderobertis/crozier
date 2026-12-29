

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AgentSessionKind(enum.StrEnum):
    """
    `job` marks a background-agent-job session (id `"job:<id>"`).
    """

    JOB = "job"
    SESSION = "session"

    def visit(self, job: typing.Callable[[], T_Result], session: typing.Callable[[], T_Result]) -> T_Result:
        if self is AgentSessionKind.JOB:
            return job()
        if self is AgentSessionKind.SESSION:
            return session()
