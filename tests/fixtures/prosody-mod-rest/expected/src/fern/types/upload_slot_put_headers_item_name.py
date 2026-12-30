

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UploadSlotPutHeadersItemName(enum.StrEnum):
    AUTHORIZATION = "Authorization"
    COOKIE = "Cookie"
    EXPIRES = "Expires"

    def visit(
        self,
        authorization: typing.Callable[[], T_Result],
        cookie: typing.Callable[[], T_Result],
        expires: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UploadSlotPutHeadersItemName.AUTHORIZATION:
            return authorization()
        if self is UploadSlotPutHeadersItemName.COOKIE:
            return cookie()
        if self is UploadSlotPutHeadersItemName.EXPIRES:
            return expires()
