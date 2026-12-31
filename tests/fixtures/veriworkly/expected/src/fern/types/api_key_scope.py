

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApiKeyScope(enum.StrEnum):
    """
    API key scopes are a fixed set — requesting any other value fails with `400`. Each scope maps
    to the `requireApiKeyScopes(...)` gate on the corresponding routes. Scope checks apply only to
    API-key callers; session callers are not scope-gated.
    """

    USER_READ = "user:read"
    USER_WRITE = "user:write"
    RESUME_READ = "resume:read"
    RESUME_WRITE = "resume:write"
    ROADMAP_READ = "roadmap:read"
    CHANGELOG_READ = "changelog:read"
    GITHUB_READ = "github:read"
    AI_WRITE = "ai:write"

    def visit(
        self,
        user_read: typing.Callable[[], T_Result],
        user_write: typing.Callable[[], T_Result],
        resume_read: typing.Callable[[], T_Result],
        resume_write: typing.Callable[[], T_Result],
        roadmap_read: typing.Callable[[], T_Result],
        changelog_read: typing.Callable[[], T_Result],
        github_read: typing.Callable[[], T_Result],
        ai_write: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApiKeyScope.USER_READ:
            return user_read()
        if self is ApiKeyScope.USER_WRITE:
            return user_write()
        if self is ApiKeyScope.RESUME_READ:
            return resume_read()
        if self is ApiKeyScope.RESUME_WRITE:
            return resume_write()
        if self is ApiKeyScope.ROADMAP_READ:
            return roadmap_read()
        if self is ApiKeyScope.CHANGELOG_READ:
            return changelog_read()
        if self is ApiKeyScope.GITHUB_READ:
            return github_read()
        if self is ApiKeyScope.AI_WRITE:
            return ai_write()
