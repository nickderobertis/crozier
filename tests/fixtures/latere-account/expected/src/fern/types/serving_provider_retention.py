

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServingProviderRetention(enum.StrEnum):
    """
    `none` when every endpoint of this provider for the model keeps nothing.
    """

    NONE = "none"
    PROVIDER = "provider"

    def visit(self, none: typing.Callable[[], T_Result], provider: typing.Callable[[], T_Result]) -> T_Result:
        if self is ServingProviderRetention.NONE:
            return none()
        if self is ServingProviderRetention.PROVIDER:
            return provider()
