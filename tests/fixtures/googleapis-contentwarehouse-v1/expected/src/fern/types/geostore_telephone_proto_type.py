

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTelephoneProtoType(enum.StrEnum):
    VOICE = "VOICE"
    FAX = "FAX"
    TDD = "TDD"
    DATA = "DATA"
    MOBILE = "MOBILE"
    MESSAGING = "MESSAGING"

    def visit(
        self,
        voice: typing.Callable[[], T_Result],
        fax: typing.Callable[[], T_Result],
        tdd: typing.Callable[[], T_Result],
        data: typing.Callable[[], T_Result],
        mobile: typing.Callable[[], T_Result],
        messaging: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTelephoneProtoType.VOICE:
            return voice()
        if self is GeostoreTelephoneProtoType.FAX:
            return fax()
        if self is GeostoreTelephoneProtoType.TDD:
            return tdd()
        if self is GeostoreTelephoneProtoType.DATA:
            return data()
        if self is GeostoreTelephoneProtoType.MOBILE:
            return mobile()
        if self is GeostoreTelephoneProtoType.MESSAGING:
            return messaging()
