

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Authorizationalreadycaptured1Description(enum.StrEnum):
    AUTHORIZATION_HAS_PREVIOUSLY_BEEN_CAPTURED = "Authorization has previously been captured."

    def visit(self, authorization_has_previously_been_captured: typing.Callable[[], T_Result]) -> T_Result:
        if self is Authorizationalreadycaptured1Description.AUTHORIZATION_HAS_PREVIOUSLY_BEEN_CAPTURED:
            return authorization_has_previously_been_captured()
