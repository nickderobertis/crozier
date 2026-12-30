

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhoneNumberType(enum.StrEnum):
    OTHER = "OTHER"
    MOBILE = "MOBILE"
    OFFICE = "OFFICE"

    def visit(
        self,
        other: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        office: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PhoneNumberType.OTHER:
            return other()
        if self is PhoneNumberType.MOBILE:
            return mobile()
        if self is PhoneNumberType.OFFICE:
            return office()
