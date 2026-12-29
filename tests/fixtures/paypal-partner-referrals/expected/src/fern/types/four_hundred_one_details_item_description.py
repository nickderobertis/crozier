

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FourHundredOneDetailsItemDescription(enum.StrEnum):
    THIS_API_CALL_IS_NOT_AUTHORIZED = "This API call is not authorized"

    def visit(self, this_api_call_is_not_authorized: typing.Callable[[], T_Result]) -> T_Result:
        if self is FourHundredOneDetailsItemDescription.THIS_API_CALL_IS_NOT_AUTHORIZED:
            return this_api_call_is_not_authorized()
