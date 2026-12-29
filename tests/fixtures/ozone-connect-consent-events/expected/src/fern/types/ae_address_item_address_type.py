

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAddressItemAddressType(enum.StrEnum):
    """
    The type of address.
    """

    BILLING = "Billing"
    BUSINESS = "Business"
    CORRESPONDENCE = "Correspondence"
    DELIVERY_TO = "DeliveryTo"
    MAIL_TO = "MailTo"
    PO_BOX = "POBox"
    POSTAL = "Postal"
    PERMANENT = "Permanent"
    RESIDENTIAL = "Residential"
    STATEMENT = "Statement"
    OTHER = "Other"

    def visit(
        self,
        billing: typing.Callable[[], T_Result],
        business: typing.Callable[[], T_Result],
        correspondence: typing.Callable[[], T_Result],
        delivery_to: typing.Callable[[], T_Result],
        mail_to: typing.Callable[[], T_Result],
        po_box: typing.Callable[[], T_Result],
        postal: typing.Callable[[], T_Result],
        permanent: typing.Callable[[], T_Result],
        residential: typing.Callable[[], T_Result],
        statement: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAddressItemAddressType.BILLING:
            return billing()
        if self is AeAddressItemAddressType.BUSINESS:
            return business()
        if self is AeAddressItemAddressType.CORRESPONDENCE:
            return correspondence()
        if self is AeAddressItemAddressType.DELIVERY_TO:
            return delivery_to()
        if self is AeAddressItemAddressType.MAIL_TO:
            return mail_to()
        if self is AeAddressItemAddressType.PO_BOX:
            return po_box()
        if self is AeAddressItemAddressType.POSTAL:
            return postal()
        if self is AeAddressItemAddressType.PERMANENT:
            return permanent()
        if self is AeAddressItemAddressType.RESIDENTIAL:
            return residential()
        if self is AeAddressItemAddressType.STATEMENT:
            return statement()
        if self is AeAddressItemAddressType.OTHER:
            return other()
