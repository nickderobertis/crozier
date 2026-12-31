

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AzureRegions(enum.StrEnum):
    CENTRALUS = "centralus"
    EASTUS2 = "eastus2"
    EASTUS = "eastus"
    FRANCECENTRAL = "francecentral"
    JAPANEAST = "japaneast"
    NORTHEUROPE = "northeurope"
    SOUTHEASTASIA = "southeastasia"
    UKSOUTH = "uksouth"
    WESTEUROPE = "westeurope"
    WESTUS2 = "westus2"

    def visit(
        self,
        centralus: typing.Callable[[], T_Result],
        eastus2: typing.Callable[[], T_Result],
        eastus: typing.Callable[[], T_Result],
        francecentral: typing.Callable[[], T_Result],
        japaneast: typing.Callable[[], T_Result],
        northeurope: typing.Callable[[], T_Result],
        southeastasia: typing.Callable[[], T_Result],
        uksouth: typing.Callable[[], T_Result],
        westeurope: typing.Callable[[], T_Result],
        westus2: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AzureRegions.CENTRALUS:
            return centralus()
        if self is AzureRegions.EASTUS2:
            return eastus2()
        if self is AzureRegions.EASTUS:
            return eastus()
        if self is AzureRegions.FRANCECENTRAL:
            return francecentral()
        if self is AzureRegions.JAPANEAST:
            return japaneast()
        if self is AzureRegions.NORTHEUROPE:
            return northeurope()
        if self is AzureRegions.SOUTHEASTASIA:
            return southeastasia()
        if self is AzureRegions.UKSOUTH:
            return uksouth()
        if self is AzureRegions.WESTEUROPE:
            return westeurope()
        if self is AzureRegions.WESTUS2:
            return westus2()
