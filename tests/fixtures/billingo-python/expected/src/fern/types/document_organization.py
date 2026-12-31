

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .document_bank_account import DocumentBankAccount


class DocumentOrganization(UniversalBaseModel):
    name: typing.Optional[str] = None
    tax_number: typing.Optional[str] = None
    bank_account: typing.Optional[DocumentBankAccount] = None
    address: typing.Optional[Address] = None
    small_taxpayer: typing.Optional[bool] = None
    ev_number: typing.Optional[str] = None
    eu_tax_number: typing.Optional[str] = None
    cash_settled: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
