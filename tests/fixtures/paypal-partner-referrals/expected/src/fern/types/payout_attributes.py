

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .country_transfer_method_currency_selection_list import CountryTransferMethodCurrencySelectionList


class PayoutAttributes(UniversalBaseModel):
    """
    Payout specific attributes.
    """

    marketplace: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, specifies that the merchant or platform is offering goods or services on behalf of 3rd party sellers.
    """

    kyc_required: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If `true`, specifies that the Kyc is required for the merchant.
    """

    country_transfer_method_currency_selection: typing.Optional[CountryTransferMethodCurrencySelectionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
