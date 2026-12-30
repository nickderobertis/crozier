

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiAudioOutputEnvironment(enum.StrEnum):
    SURROUNDING_USERS = "SURROUNDING_USERS"
    AUTHENTICATED_USER_ONLY = "AUTHENTICATED_USER_ONLY"

    def visit(
        self, surrounding_users: typing.Callable[[], T_Result], authenticated_user_only: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AssistantApiAudioOutputEnvironment.SURROUNDING_USERS:
            return surrounding_users()
        if self is AssistantApiAudioOutputEnvironment.AUTHENTICATED_USER_ONLY:
            return authenticated_user_only()
