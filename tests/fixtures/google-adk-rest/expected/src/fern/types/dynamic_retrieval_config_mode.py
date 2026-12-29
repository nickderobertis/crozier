

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DynamicRetrievalConfigMode(enum.StrEnum):
    """
    The mode of the predictor to be used in dynamic retrieval.
    """

    MODE_UNSPECIFIED = "MODE_UNSPECIFIED"
    MODE_DYNAMIC = "MODE_DYNAMIC"

    def visit(
        self, mode_unspecified: typing.Callable[[], T_Result], mode_dynamic: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is DynamicRetrievalConfigMode.MODE_UNSPECIFIED:
            return mode_unspecified()
        if self is DynamicRetrievalConfigMode.MODE_DYNAMIC:
            return mode_dynamic()
