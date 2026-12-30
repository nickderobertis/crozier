

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AnkoleWebWorkerFileControllerIndexRequestRoot(enum.StrEnum):
    USER_FILES = "user_files"
    AGENT_INSTALLED_SKILLS = "agent_installed_skills"
    AGENT_SESSIONS = "agent_sessions"

    def visit(
        self,
        user_files: typing.Callable[[], T_Result],
        agent_installed_skills: typing.Callable[[], T_Result],
        agent_sessions: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AnkoleWebWorkerFileControllerIndexRequestRoot.USER_FILES:
            return user_files()
        if self is AnkoleWebWorkerFileControllerIndexRequestRoot.AGENT_INSTALLED_SKILLS:
            return agent_installed_skills()
        if self is AnkoleWebWorkerFileControllerIndexRequestRoot.AGENT_SESSIONS:
            return agent_sessions()
