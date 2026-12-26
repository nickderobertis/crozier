

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchView(enum.StrEnum):
    """
    This view controls which fields are populated in the search response. A lighter
    view will result in faster response times and higher reliability.
    """

    I_DS = "IDs"
    CORE = "Core"
    FULL = "Full"

    def visit(
        self,
        i_ds: typing.Callable[[], T_Result],
        core: typing.Callable[[], T_Result],
        full: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchView.I_DS:
            return i_ds()
        if self is SearchView.CORE:
            return core()
        if self is SearchView.FULL:
            return full()
