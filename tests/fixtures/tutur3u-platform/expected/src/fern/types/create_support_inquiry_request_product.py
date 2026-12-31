

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateSupportInquiryRequestProduct(enum.StrEnum):
    WEB = "web"
    NOVA = "nova"
    REWISE = "rewise"
    CALENDAR = "calendar"
    FINANCE = "finance"
    TUDO = "tudo"
    TUMEET = "tumeet"
    SHORTENER = "shortener"
    QR = "qr"
    DRIVE = "drive"
    MAIL = "mail"
    OTHER = "other"

    def visit(
        self,
        web: typing.Callable[[], T_Result],
        nova: typing.Callable[[], T_Result],
        rewise: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        finance: typing.Callable[[], T_Result],
        tudo: typing.Callable[[], T_Result],
        tumeet: typing.Callable[[], T_Result],
        shortener: typing.Callable[[], T_Result],
        qr: typing.Callable[[], T_Result],
        drive: typing.Callable[[], T_Result],
        mail: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateSupportInquiryRequestProduct.WEB:
            return web()
        if self is CreateSupportInquiryRequestProduct.NOVA:
            return nova()
        if self is CreateSupportInquiryRequestProduct.REWISE:
            return rewise()
        if self is CreateSupportInquiryRequestProduct.CALENDAR:
            return calendar()
        if self is CreateSupportInquiryRequestProduct.FINANCE:
            return finance()
        if self is CreateSupportInquiryRequestProduct.TUDO:
            return tudo()
        if self is CreateSupportInquiryRequestProduct.TUMEET:
            return tumeet()
        if self is CreateSupportInquiryRequestProduct.SHORTENER:
            return shortener()
        if self is CreateSupportInquiryRequestProduct.QR:
            return qr()
        if self is CreateSupportInquiryRequestProduct.DRIVE:
            return drive()
        if self is CreateSupportInquiryRequestProduct.MAIL:
            return mail()
        if self is CreateSupportInquiryRequestProduct.OTHER:
            return other()
