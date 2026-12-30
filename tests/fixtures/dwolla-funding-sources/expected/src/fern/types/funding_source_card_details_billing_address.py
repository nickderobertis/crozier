

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FundingSourceCardDetailsBillingAddress(UniversalBaseModel):
    """
    The billing address associated with the card
    """

    address1: typing.Optional[str] = pydantic.Field(default=None)
    """
    First line of the street address
    """

    address2: typing.Optional[str] = pydantic.Field(default=None)
    """
    Second line of the street address (optional)
    """

    address3: typing.Optional[str] = pydantic.Field(default=None)
    """
    Third line of the street address (optional)
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City name
    """

    state_province_region: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stateProvinceRegion"),
        pydantic.Field(alias="stateProvinceRegion", description="Two-letter state, province, or region code"),
    ] = None
    """
    Two-letter state, province, or region code
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Two-letter country code (ISO 3166-1 alpha-2)
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Postal code or ZIP code"),
    ] = None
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
