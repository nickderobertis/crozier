

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreateCustomerCardFundingSourceWithExchangeCardDetailsBillingAddress(UniversalBaseModel):
    """
    The billing address associated with the card
    """

    address1: str = pydantic.Field()
    """
    First line of the street address. Must be 50 characters or less.
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Second line of the street address (optional). Must be 100 characters or less.
    """

    address3: typing.Optional[str] = pydantic.Field(default=None)
    """
    Third line of the street address (optional). Must be 100 characters or less.
    """

    city: str = pydantic.Field()
    """
    City name. Must be 50 characters or less.
    """

    state_province_region: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="stateProvinceRegion"),
        pydantic.Field(alias="stateProvinceRegion", description="Two-letter state, province, or region code."),
    ]
    """
    Two-letter state, province, or region code.
    """

    country: str = pydantic.Field()
    """
    Two-letter country code (ISO 3166-1 alpha-2)
    """

    postal_code: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Postal code or ZIP code"),
    ]
    """
    Postal code or ZIP code
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
