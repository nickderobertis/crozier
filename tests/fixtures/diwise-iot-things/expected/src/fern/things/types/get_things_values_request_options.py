

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetThingsValuesRequestOptions(enum.StrEnum):
    GROUP_BY_ID = "groupByID"
    GROUP_BY_REF = "groupByRef"

    def visit(
        self, group_by_id: typing.Callable[[], T_Result], group_by_ref: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GetThingsValuesRequestOptions.GROUP_BY_ID:
            return group_by_id()
        if self is GetThingsValuesRequestOptions.GROUP_BY_REF:
            return group_by_ref()
