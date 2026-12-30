

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PhoneType(enum.StrEnum):
    """
    The phone type.
    """

    FAX = "FAX"
    HOME = "HOME"
    MOBILE = "MOBILE"
    OTHER = "OTHER"
    PAGER = "PAGER"

    def visit(
        self,
        fax: typing.Callable[[], T_Result],
        home: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
        pager: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PhoneType.FAX:
            return fax()
        if self is PhoneType.HOME:
            return home()
        if self is PhoneType.MOBILE:
            return mobile()
        if self is PhoneType.OTHER:
            return other()
        if self is PhoneType.PAGER:
            return pager()
