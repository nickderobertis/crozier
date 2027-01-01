

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InternalConfigurationErrorError(enum.StrEnum):
    BACKEND_INTERNAL_TOKEN_IS_NOT_CONFIGURED = "backend internal token is not configured"

    def visit(self, backend_internal_token_is_not_configured: typing.Callable[[], T_Result]) -> T_Result:
        if self is InternalConfigurationErrorError.BACKEND_INTERNAL_TOKEN_IS_NOT_CONFIGURED:
            return backend_internal_token_is_not_configured()
