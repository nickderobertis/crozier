

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetQueuesRequestShow(enum.StrEnum):
    ALL = "all"
    ENABLED = "enabled"
    POPULATED = "populated"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
        populated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetQueuesRequestShow.ALL:
            return all_()
        if self is GetQueuesRequestShow.ENABLED:
            return enabled()
        if self is GetQueuesRequestShow.POPULATED:
            return populated()
