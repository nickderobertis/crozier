

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationFormDtoCreationAllowedAddressTypesItem(enum.StrEnum):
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
        if self is OrganizationFormDtoCreationAllowedAddressTypesItem.ADDRESS:
            return address()
        if self is OrganizationFormDtoCreationAllowedAddressTypesItem.IATA:
            return iata()
        if self is OrganizationFormDtoCreationAllowedAddressTypesItem.LOCODE:
            return locode()
        if self is OrganizationFormDtoCreationAllowedAddressTypesItem.CITY:
            return city()
        if self is OrganizationFormDtoCreationAllowedAddressTypesItem.FREETEXT:
            return freetext()
