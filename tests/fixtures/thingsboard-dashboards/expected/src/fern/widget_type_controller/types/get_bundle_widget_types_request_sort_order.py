

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesRequestSortOrder(enum.StrEnum):
    ASC_DESC = "ASC, DESC"

    def visit(self, asc_desc: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetBundleWidgetTypesRequestSortOrder.ASC_DESC:
            return asc_desc()
