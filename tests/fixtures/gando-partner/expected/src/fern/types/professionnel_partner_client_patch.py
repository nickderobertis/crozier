

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProfessionnelPartnerClientPatch(UniversalBaseModel):
    """
    Patch a business client. At least one field is required; `companyName` required when `clientType` is professionnel.
    """

    first_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="firstName"),
        pydantic.Field(alias="firstName", description="Updated first name"),
    ] = None
    """
    Updated first name
    """

    last_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastName"),
        pydantic.Field(alias="lastName", description="Updated last name"),
    ] = None
    """
    Updated last name
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Updated phone number
    """

    siren: typing.Optional[str] = pydantic.Field(default=None)
    """
    Updated SIREN
    """

    tva_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tvaNumber"),
        pydantic.Field(alias="tvaNumber", description="Updated VAT number"),
    ] = None
    """
    Updated VAT number
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Updated country
    """

    street: typing.Optional[str] = pydantic.Field(default=None)
    """
    Updated street address
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    Updated city
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Updated postal code"),
    ] = None
    """
    Updated postal code
    """

    company_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="companyName"),
        pydantic.Field(
            alias="companyName",
            description="Updated company name (required when setting `clientType` to professionnel)",
        ),
    ] = None
    """
    Updated company name (required when setting `clientType` to professionnel)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
