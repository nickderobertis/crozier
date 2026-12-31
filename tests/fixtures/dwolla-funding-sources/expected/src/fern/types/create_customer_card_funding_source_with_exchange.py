

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_card_funding_source_with_exchange_card_details import (
    CreateCustomerCardFundingSourceWithExchangeCardDetails,
)
from .create_customer_card_funding_source_with_exchange_links import CreateCustomerCardFundingSourceWithExchangeLinks


class CreateCustomerCardFundingSourceWithExchange(UniversalBaseModel):
    """
    Schema for creating a debit card funding source using an Exchange. Used for Push to Card.
    """

    links: typing_extensions.Annotated[
        CreateCustomerCardFundingSourceWithExchangeLinks, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ]
    name: str = pydantic.Field()
    """
    Arbitrary nickname for the debit card funding source. Must be 50 characters or less.
    """

    card_details: typing_extensions.Annotated[
        CreateCustomerCardFundingSourceWithExchangeCardDetails,
        FieldMetadata(alias="cardDetails"),
        pydantic.Field(alias="cardDetails"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
