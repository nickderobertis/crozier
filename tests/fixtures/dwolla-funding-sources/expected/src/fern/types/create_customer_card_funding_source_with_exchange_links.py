

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .create_customer_card_funding_source_with_exchange_links_exchange import (
    CreateCustomerCardFundingSourceWithExchangeLinksExchange,
)


class CreateCustomerCardFundingSourceWithExchangeLinks(UniversalBaseModel):
    exchange: CreateCustomerCardFundingSourceWithExchangeLinksExchange

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
