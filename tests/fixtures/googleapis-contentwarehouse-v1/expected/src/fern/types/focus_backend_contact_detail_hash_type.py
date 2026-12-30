

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FocusBackendContactDetailHashType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    PHONE = "PHONE"
    EMAIL = "EMAIL"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FocusBackendContactDetailHashType.UNSPECIFIED:
            return unspecified()
        if self is FocusBackendContactDetailHashType.PHONE:
            return phone()
        if self is FocusBackendContactDetailHashType.EMAIL:
            return email()
