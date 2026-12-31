

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAuthinfoResponseAuthMethod(enum.StrEnum):
    """
    What kind of authentication was used
    """

    USER_SESSION = "user_session"
    INTERNAL = "internal"
    STATIC_API_KEY = "static_api_key"

    def visit(
        self,
        user_session: typing.Callable[[], T_Result],
        internal: typing.Callable[[], T_Result],
        static_api_key: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAuthinfoResponseAuthMethod.USER_SESSION:
            return user_session()
        if self is GetAuthinfoResponseAuthMethod.INTERNAL:
            return internal()
        if self is GetAuthinfoResponseAuthMethod.STATIC_API_KEY:
            return static_api_key()
