

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerTrawlerPrivateFetchReplyDataDependentFetchType(enum.StrEnum):
    """
    Dependent fetch type
    """

    DEPENDENT_UNSPECIFIED = "DEPENDENT_UNSPECIFIED"
    DEPENDENT_COMPOSITE_FETCH = "DEPENDENT_COMPOSITE_FETCH"

    def visit(
        self,
        dependent_unspecified: typing.Callable[[], T_Result],
        dependent_composite_fetch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerTrawlerPrivateFetchReplyDataDependentFetchType.DEPENDENT_UNSPECIFIED:
            return dependent_unspecified()
        if self is TrawlerTrawlerPrivateFetchReplyDataDependentFetchType.DEPENDENT_COMPOSITE_FETCH:
            return dependent_composite_fetch()
