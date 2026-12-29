

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AePostalAddressAddressType(enum.StrEnum):
    """
    The type of address. Omitted if type not held.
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
        if self is AePostalAddressAddressType.BILLING:
            return billing()
        if self is AePostalAddressAddressType.BUSINESS:
            return business()
        if self is AePostalAddressAddressType.CORRESPONDENCE:
            return correspondence()
        if self is AePostalAddressAddressType.DELIVERY_TO:
            return delivery_to()
        if self is AePostalAddressAddressType.MAIL_TO:
            return mail_to()
        if self is AePostalAddressAddressType.PO_BOX:
            return po_box()
        if self is AePostalAddressAddressType.POSTAL:
            return postal()
        if self is AePostalAddressAddressType.PERMANENT:
            return permanent()
        if self is AePostalAddressAddressType.RESIDENTIAL:
            return residential()
        if self is AePostalAddressAddressType.STATEMENT:
            return statement()
        if self is AePostalAddressAddressType.OTHER:
            return other()
