

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberLeaseTextFeatureStatus(enum.StrEnum):
    """
    A status of a text feature. Available values: DISABLED, ENABLED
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
        if self is NumberLeaseTextFeatureStatus.UNSUPPORTED:
            return unsupported()
        if self is NumberLeaseTextFeatureStatus.PENDING:
            return pending()
        if self is NumberLeaseTextFeatureStatus.DISABLED:
            return disabled()
        if self is NumberLeaseTextFeatureStatus.ENABLED:
            return enabled()
