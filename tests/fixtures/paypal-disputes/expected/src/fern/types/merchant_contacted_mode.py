

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MerchantContactedMode(enum.StrEnum):
    """
    The method used to contact the merchant.
    """

    WEBSITE = "WEBSITE"
    PHONE = "PHONE"
    EMAIL = "EMAIL"
    WRITTEN = "WRITTEN"
    IN_PERSON = "IN_PERSON"

    def visit(
        self,
        website: typing.Callable[[], T_Result],
        phone: typing.Callable[[], T_Result],
        email: typing.Callable[[], T_Result],
        written: typing.Callable[[], T_Result],
        in_person: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MerchantContactedMode.WEBSITE:
            return website()
        if self is MerchantContactedMode.PHONE:
            return phone()
        if self is MerchantContactedMode.EMAIL:
            return email()
        if self is MerchantContactedMode.WRITTEN:
            return written()
        if self is MerchantContactedMode.IN_PERSON:
            return in_person()
