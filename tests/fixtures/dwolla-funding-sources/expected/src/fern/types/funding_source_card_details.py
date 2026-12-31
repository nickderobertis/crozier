

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .funding_source_card_details_billing_address import FundingSourceCardDetailsBillingAddress


class FundingSourceCardDetails(UniversalBaseModel):
    """
    Card-specific details. Only present when type is 'card'.
    """

    brand: typing.Optional[str] = pydantic.Field(default=None)
    """
    The card brand/network (e.g., Visa, Mastercard, American Express)
    """

    last_four: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastFour"),
        pydantic.Field(alias="lastFour", description="The last four digits of the card number"),
    ] = None
    """
    The last four digits of the card number
    """

    expiration_month: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expirationMonth"),
        pydantic.Field(alias="expirationMonth", description="The card expiration month (1-12)"),
    ] = None
    """
    The card expiration month (1-12)
    """

    expiration_year: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expirationYear"),
        pydantic.Field(alias="expirationYear", description="The card expiration year (4-digit year)"),
    ] = None
    """
    The card expiration year (4-digit year)
    """

    name_on_card: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="nameOnCard"),
        pydantic.Field(alias="nameOnCard", description="The cardholder name as it appears on the card"),
    ] = None
    """
    The cardholder name as it appears on the card
    """

    bin: typing.Optional[str] = pydantic.Field(default=None)
    """
    Bank Identification Number (BIN) - the first 6-8 digits of the card number
    """

    billing_address: typing_extensions.Annotated[
        typing.Optional[FundingSourceCardDetailsBillingAddress],
        FieldMetadata(alias="billingAddress"),
        pydantic.Field(alias="billingAddress", description="The billing address associated with the card"),
    ] = None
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
