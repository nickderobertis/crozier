

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetBundleWidgetTypesInfosRequestDeprecatedFilter(enum.StrEnum):
    ALL = "ALL"
    ACTUAL = "ACTUAL"
    DEPRECATED = "DEPRECATED"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        actual: typing.Callable[[], T_Result],
        deprecated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetBundleWidgetTypesInfosRequestDeprecatedFilter.ALL:
            return all_()
        if self is GetBundleWidgetTypesInfosRequestDeprecatedFilter.ACTUAL:
            return actual()
        if self is GetBundleWidgetTypesInfosRequestDeprecatedFilter.DEPRECATED:
            return deprecated()
