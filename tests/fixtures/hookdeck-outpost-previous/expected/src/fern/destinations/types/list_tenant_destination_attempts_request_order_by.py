

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListTenantDestinationAttemptsRequestOrderBy(enum.StrEnum):
    TIME = "time"

    def visit(self, time: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListTenantDestinationAttemptsRequestOrderBy.TIME:
            return time()
