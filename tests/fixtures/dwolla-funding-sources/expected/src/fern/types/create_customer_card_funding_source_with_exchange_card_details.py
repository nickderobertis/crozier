

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_card_funding_source_with_exchange_card_details_billing_address import (
    CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress,
)


class CreateCustomerCardFundingSourceWithExchangeCardDetails(UniversalBaseModel):
    first_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName", description="Cardholder first name")
    ]
    """
    Cardholder first name
    """

    last_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="Cardholder last name")
    ]
    """
    Cardholder last name
    """

    billing_address: typing_extensions.Annotated[
        CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress,
        FieldMetadata(alias="billingAddress"),
        pydantic.Field(alias="billingAddress", description="The billing address associated with the card"),
    ]
    """
    The billing address associated with the card
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
