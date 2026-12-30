

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreTelephoneProtoContactCategory(enum.StrEnum):
    """
    Disambiguates between the types of information or service a caller might seek when contacting this phone number.
    """

    CONTACT_CATEGORY_UNSPECIFIED = "CONTACT_CATEGORY_UNSPECIFIED"
    CUSTOMER_SERVICE = "CUSTOMER_SERVICE"
    RESERVATIONS = "RESERVATIONS"
    SALES = "SALES"

    def visit(
        self,
        contact_category_unspecified: typing.Callable[[], T_Result],
        customer_service: typing.Callable[[], T_Result],
        reservations: typing.Callable[[], T_Result],
        sales: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GeostoreTelephoneProtoContactCategory.CONTACT_CATEGORY_UNSPECIFIED:
            return contact_category_unspecified()
        if self is GeostoreTelephoneProtoContactCategory.CUSTOMER_SERVICE:
            return customer_service()
        if self is GeostoreTelephoneProtoContactCategory.RESERVATIONS:
            return reservations()
        if self is GeostoreTelephoneProtoContactCategory.SALES:
            return sales()
