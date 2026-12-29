

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportOptionsUpdatePolicy(enum.StrEnum):
    LAST_UPDATE_TIME = "lastUpdateTime"
    ALWAYS = "always"
    SKIP_EXISTING = "skipExisting"

    def visit(
        self,
        last_update_time: typing.Callable[[], T_Result],
        always: typing.Callable[[], T_Result],
        skip_existing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImportOptionsUpdatePolicy.LAST_UPDATE_TIME:
            return last_update_time()
        if self is ImportOptionsUpdatePolicy.ALWAYS:
            return always()
        if self is ImportOptionsUpdatePolicy.SKIP_EXISTING:
            return skip_existing()
