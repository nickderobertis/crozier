

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .address import Address
from .partner_custom_billing_settings import PartnerCustomBillingSettings
from .partner_tax_type import PartnerTaxType


class Partner(UniversalBaseModel):
    id: typing.Optional[int] = None
    name: typing.Optional[str] = None
    address: typing.Optional[Address] = None
    emails: typing.Optional[typing.List[str]] = None
    taxcode: typing.Optional[str] = None
    iban: typing.Optional[str] = None
    swift: typing.Optional[str] = None
    account_number: typing.Optional[str] = None
    phone: typing.Optional[str] = None
    general_ledger_number: typing.Optional[str] = None
    tax_type: typing.Optional[PartnerTaxType] = None
    custom_billing_settings: typing.Optional[PartnerCustomBillingSettings] = None
    group_member_tax_number: typing.Optional[str] = pydantic.Field(default=None)
    """
    The tax number of group member. Send tax number for update. Send empty string for delete. Ignored if omitted.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
