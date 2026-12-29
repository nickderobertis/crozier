

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus(enum.StrEnum):
    """
    The Status reflecting the Authorizer's final decision regarding the request
    """

    PENDING = "Pending"
    APPROVED = "Approved"
    REJECTED = "Rejected"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus.PENDING:
            return pending()
        if self is AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus.APPROVED:
            return approved()
        if self is AeMetaMultiAuthorizationAuthorizationsItemAuthorizationStatus.REJECTED:
            return rejected()
