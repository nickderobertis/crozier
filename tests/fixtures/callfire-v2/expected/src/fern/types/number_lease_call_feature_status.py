

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberLeaseCallFeatureStatus(enum.StrEnum):
    """
    A status of a call feature. Available values: DISABLED, ENABLED
    """

    UNSUPPORTED = "UNSUPPORTED"
    PENDING = "PENDING"
    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    def visit(
        self,
        unsupported: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
        enabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NumberLeaseCallFeatureStatus.UNSUPPORTED:
            return unsupported()
        if self is NumberLeaseCallFeatureStatus.PENDING:
            return pending()
        if self is NumberLeaseCallFeatureStatus.DISABLED:
            return disabled()
        if self is NumberLeaseCallFeatureStatus.ENABLED:
            return enabled()
