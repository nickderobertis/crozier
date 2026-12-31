

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RetiredLegacyApiRouteError(enum.StrEnum):
    ENDPOINT_REMOVED = "ENDPOINT_REMOVED"

    def visit(self, endpoint_removed: typing.Callable[[], T_Result]) -> T_Result:
        if self is RetiredLegacyApiRouteError.ENDPOINT_REMOVED:
            return endpoint_removed()
