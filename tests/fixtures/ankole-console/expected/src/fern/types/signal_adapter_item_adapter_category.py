

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalAdapterItemAdapterCategory(enum.StrEnum):
    ENTERPRISE_IM = "enterprise_im"
    CONSUMER_IM = "consumer_im"
    EMAIL = "email"

    def visit(
        self,
        enterprise_im: typing.Callable[[], T_Result],
        consumer_im: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SignalAdapterItemAdapterCategory.ENTERPRISE_IM:
            return enterprise_im()
        if self is SignalAdapterItemAdapterCategory.CONSUMER_IM:
            return consumer_im()
        if self is SignalAdapterItemAdapterCategory.EMAIL:
            return email()
