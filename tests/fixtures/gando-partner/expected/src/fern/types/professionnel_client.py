

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ProfessionnelClient(UniversalBaseModel):
    """
    Create a business client. `companyName` is required.
    """

    account_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountId"),
        pydantic.Field(alias="accountId", description="Target rental operator account id (required on create)"),
    ] = None
    """
    Target rental operator account id (required on create)
    """

    first_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="firstName"), pydantic.Field(alias="firstName", description="Client first name")
    ]
    """
    Client first name
    """

    last_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="lastName"), pydantic.Field(alias="lastName", description="Client last name")
    ]
    """
    Client last name
    """

    email: str = pydantic.Field()
    """
    Client email (unique per account)
    """

    phone: typing.Optional[str] = pydantic.Field(default=None)
    """
    Phone number in E.164 or local format
    """

    siren: typing.Optional[str] = pydantic.Field(default=None)
    """
    French SIREN (9 digits), for business clients
    """

    tva_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tvaNumber"),
        pydantic.Field(alias="tvaNumber", description="EU VAT number"),
    ] = None
    """
    EU VAT number
    """

    country: typing.Optional[str] = pydantic.Field(default=None)
    """
    Country name or ISO code
    """

    street: typing.Optional[str] = pydantic.Field(default=None)
    """
    Street address line
    """

    city: typing.Optional[str] = pydantic.Field(default=None)
    """
    City
    """

    postal_code: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="postalCode"),
        pydantic.Field(alias="postalCode", description="Postal or ZIP code"),
    ] = None
    """
    Postal or ZIP code
    """

    company_name: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="companyName"),
        pydantic.Field(alias="companyName", description="Legal or trade name (required for professionnel)"),
    ]
    """
    Legal or trade name (required for professionnel)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
