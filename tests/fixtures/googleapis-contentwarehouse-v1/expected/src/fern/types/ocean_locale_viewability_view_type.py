

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OceanLocaleViewabilityViewType(enum.StrEnum):
    """
    The viewability specified for this locale.
    """

    VIEW_NONE = "VIEW_NONE"
    VIEW_METADATA = "VIEW_METADATA"
    VIEW_SNIPPET = "VIEW_SNIPPET"
    VIEW_FIXED = "VIEW_FIXED"
    VIEW_PARTIAL = "VIEW_PARTIAL"
    VIEW_FULL = "VIEW_FULL"

    def visit(
        self,
        view_none: typing.Callable[[], T_Result],
        view_metadata: typing.Callable[[], T_Result],
        view_snippet: typing.Callable[[], T_Result],
        view_fixed: typing.Callable[[], T_Result],
        view_partial: typing.Callable[[], T_Result],
        view_full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OceanLocaleViewabilityViewType.VIEW_NONE:
            return view_none()
        if self is OceanLocaleViewabilityViewType.VIEW_METADATA:
            return view_metadata()
        if self is OceanLocaleViewabilityViewType.VIEW_SNIPPET:
            return view_snippet()
        if self is OceanLocaleViewabilityViewType.VIEW_FIXED:
            return view_fixed()
        if self is OceanLocaleViewabilityViewType.VIEW_PARTIAL:
            return view_partial()
        if self is OceanLocaleViewabilityViewType.VIEW_FULL:
            return view_full()
