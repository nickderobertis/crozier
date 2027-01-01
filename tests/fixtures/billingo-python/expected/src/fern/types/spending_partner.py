

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address


class SpendingPartner(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    tax_code: typing.Optional[str] = None
    address: typing.Optional[Address] = None
    iban: typing.Optional[str] = None
    swift: typing.Optional[str] = None
    account_number: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    internal_comment: typing.Optional[str] = None
    group_member_tax_number: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
