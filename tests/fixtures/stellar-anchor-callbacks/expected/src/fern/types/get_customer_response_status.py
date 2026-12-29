

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GetCustomerResponseStatus(enum.StrEnum):
    ACCEPTED = "ACCEPTED"
    PROCESSING = "PROCESSING"
    NEEDS_INFO = "NEEDS_INFO"
    REJECTED = "REJECTED"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        needs_info: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetCustomerResponseStatus.ACCEPTED:
            return accepted()
        if self is GetCustomerResponseStatus.PROCESSING:
            return processing()
        if self is GetCustomerResponseStatus.NEEDS_INFO:
            return needs_info()
        if self is GetCustomerResponseStatus.REJECTED:
            return rejected()
