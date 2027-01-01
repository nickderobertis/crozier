

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationFormDtoAllowedAddressTypesItem(enum.StrEnum):
    ADDRESS = "ADDRESS"
    IATA = "IATA"
    LOCODE = "LOCODE"
    CITY = "CITY"
    FREETEXT = "FREETEXT"

    def visit(
        self,
        address: typing.Callable[[], T_Result],
        iata: typing.Callable[[], T_Result],
        locode: typing.Callable[[], T_Result],
        city: typing.Callable[[], T_Result],
        freetext: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrganizationFormDtoAllowedAddressTypesItem.ADDRESS:
            return address()
        if self is OrganizationFormDtoAllowedAddressTypesItem.IATA:
            return iata()
        if self is OrganizationFormDtoAllowedAddressTypesItem.LOCODE:
            return locode()
        if self is OrganizationFormDtoAllowedAddressTypesItem.CITY:
            return city()
        if self is OrganizationFormDtoAllowedAddressTypesItem.FREETEXT:
            return freetext()
