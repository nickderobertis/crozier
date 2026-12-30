

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleAssistantEmbeddedV1TimersStateFetchError(enum.StrEnum):
    """
    Indicates if an error occurred while fetching timer state. If this value is missing, it can be assumed that the state fetch was successful.
    """

    STATE_FETCH_ERROR_UNSPECIFIED = "STATE_FETCH_ERROR_UNSPECIFIED"
    STATE_FETCH_ERROR_TIMEOUT = "STATE_FETCH_ERROR_TIMEOUT"
    STATE_FETCH_ERROR_UNSUPPORTED = "STATE_FETCH_ERROR_UNSUPPORTED"

    def visit(
        self,
        state_fetch_error_unspecified: typing.Callable[[], T_Result],
        state_fetch_error_timeout: typing.Callable[[], T_Result],
        state_fetch_error_unsupported: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleAssistantEmbeddedV1TimersStateFetchError.STATE_FETCH_ERROR_UNSPECIFIED:
            return state_fetch_error_unspecified()
        if self is GoogleAssistantEmbeddedV1TimersStateFetchError.STATE_FETCH_ERROR_TIMEOUT:
            return state_fetch_error_timeout()
        if self is GoogleAssistantEmbeddedV1TimersStateFetchError.STATE_FETCH_ERROR_UNSUPPORTED:
            return state_fetch_error_unsupported()
