

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryVenomStatusState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    INSERTED = "INSERTED"
    RESPONDED = "RESPONDED"
    NOT_INSERTED = "NOT_INSERTED"
    DELETED = "DELETED"
    NOT_DELETED = "NOT_DELETED"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        inserted: typing.Callable[[], T_Result],
        responded: typing.Callable[[], T_Result],
        not_inserted: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        not_deleted: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryVenomStatusState.UNKNOWN_STATE:
            return unknown_state()
        if self is ImageRepositoryVenomStatusState.INSERTED:
            return inserted()
        if self is ImageRepositoryVenomStatusState.RESPONDED:
            return responded()
        if self is ImageRepositoryVenomStatusState.NOT_INSERTED:
            return not_inserted()
        if self is ImageRepositoryVenomStatusState.DELETED:
            return deleted()
        if self is ImageRepositoryVenomStatusState.NOT_DELETED:
            return not_deleted()
