

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonEighteen(enum.StrEnum):
    API_QUOTA_EXCEEDED = "API quota exceeded"

    def visit(self, api_quota_exceeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonEighteen.API_QUOTA_EXCEEDED:
            return api_quota_exceeded()
